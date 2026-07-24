# rspace-webdav-connector
RSpace WebDav connector allows you to connect WebDav compatible resources (Eg. nextcloud) as a institutional filestore.

The connector has only been tested on NextCloud. It is possible to support other WebDav since the connector supports custom WebDav server URLs and paths.
# Launching the docker image

## Docker Compose

Use this compose snippet below:
```
services:
  rspace-webdav-connector:
    image: rspaceops/rspace-webdav-connector:latest
    container_name: rspace-webdav-connector
    restart: always
    ports:
      - "2022:2022"
    environment:
      SEE BELOW FOR DIFFERENT OPTIONS
    volumes:
      - rspace_wv_keys:/data/keys
volumes:
  rspace_wv_keys:
 ```

Depending on if you're connecting to Nextcloud or a different WebDav provider, use the following enviroment block

Nextcloud:
```
    environment:
      WEBDAV_VENDOR: nextcloud
      NEXTCLOUD_SERVER_URL: https://YOUR-NEXTCLOUD.URL
```

Other WebDav servers:
```
    environment:
      WEBDAV_VENDOR: other
      WEBDAV_OTHER_SERVER_URL: https://YOUR-DAV.URL
      WEBDAV_OTHER_PATH: /webdav/
```
