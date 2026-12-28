#!/usr/bin/env python3
import sys, json, os, re, requests, subprocess
from urllib.parse import quote

try:
    data = json.load(sys.stdin)
    user = data["user"]
    password = data["pass"]
except (ValueError, KeyError, TypeError):
    sys.exit(1)

if not isinstance(user, str) or not isinstance(password, str):
    sys.exit(1)

# Validate allowed username characters.
if not re.fullmatch(r"[A-Za-z0-9_.@£'-]+", user):
    sys.exit(1)

# Prevent URL path traversal through dot segments.
if user in (".", ".."):
    sys.exit(1)

# Reject passwords incompatible with rclone stdin handling.
if "\n" in password or "\r" in password:
    sys.exit(1)
 
vendor = os.environ.get("WEBDAV_VENDOR", "nextcloud").strip().lower()
 
if vendor == "nextcloud":
    base_url = os.environ.get("NEXTCLOUD_SERVER_URL")
    path_template = os.environ.get("NEXTCLOUD_PATH", "/remote.php/dav/files/{user}/")
elif vendor == "other":
    base_url = os.environ.get("WEBDAV_OTHER_SERVER_URL")
    path_template = os.environ.get("WEBDAV_OTHER_PATH", "/")
else:
    sys.exit(1)
 
if not base_url:
    sys.exit(1)
 
path = path_template.replace("{user}", quote(user, safe=""))
webdav_url = base_url.rstrip("/") + "/" + path.lstrip("/")
if not webdav_url.endswith("/"):
    webdav_url += "/"
 
try:
    check = requests.request(
        "PROPFIND", webdav_url, auth=(user.encode("utf-8"), password.encode("utf-8")),
        headers={"Depth": "0"}, timeout=10,
        allow_redirects=False
    )
except requests.RequestException:
    sys.exit("cannot reach WebDAV server")

if check.status_code == 401:
    sys.exit("wrong username or password")
if check.status_code != 207:
    sys.exit(f"WebDAV server returned HTTP {check.status_code}")
 
try:
    obscured = subprocess.run(
        ["rclone", "obscure", "-"],
        input=password + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
        timeout=5
    ).stdout.strip()
except (subprocess.SubprocessError, OSError):
    sys.exit(1)

if not obscured:
    sys.exit(1) 
 
def rclone_quote(value):
    return "'" + value.replace("'", "''") + "'"
 
 
connection_string = ":webdav,url={},vendor={},user={},pass={}:".format(
    rclone_quote(webdav_url), vendor, rclone_quote(user), rclone_quote(obscured)
)
 
config = {
    "type": "combine",
    "upstreams": "root-directory=" + connection_string,
    "_root": ""
}
 
print(json.dumps(config))
