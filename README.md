# rspace-webdav-connector
RSpace WebDAV connector allows you to connect WebDAV compatible resources (Eg. nextcloud) as a institutional filestore.

The connector has only been tested on NextCloud. It is possible to support other WebDav since the connector supports custom WebDAV server URLs and paths.
# Launching the docker image

## Docker Compose
**RSpace Docker comes with the WebDAV connector pre-bundled**

Use this compose snippet below:
```
services:
  rspace-webdav-connector:
    image: rspaceops/rspace-webdav-connector:latest
    container_name: rspace-webdav-connector
    restart: always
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

For the server URL always use the base URL, Eg. https://mywebdavserver.com

For Nextcloud the path is already pre-filled

For custom WebDAV servers, add the path as /seafdav/ (for SeaFile). That will give the complete WebDAV URL as https://mywebdavserver.com/seafdav/. We have tested this with OpenCloud and SeaFile. Others should work, if you run into any issues please create a GitHub issues

# How to use in RSpace

Once your docker container has started, login into RSpace and go to System --> Configuration --> Institutional File Systems

Click Add a New Filesystem

Select the following options:
- Client Type: SFTP
- Name: <Name of your File Store>
- URL: rspace-webdav-connector:2022 (if you're not running RSpace on Docker then bind the port 2022 to localhost in your docker-compose file and then enter 127.0.0.1:2022 here)
- SFTP server public key: <Enter your public key here>
- Authentication Type: Username/Password
- Status: Enabled

To obtain your public key run 'docker exec rspace-webdav-connector cat /data/keys/ssh_host_rsa_key.pub'. Paste the main body of the key (do not enter ssh-rsa or root@hostname - just the bit in the middle containing the key)

Next, go into the RSpace Gallery, Create --> Add a File system and then select the name of the file store you just created.

Click "Choose Filesystem" and then it will ask you for your WebDAV login details (for nextcloud this could be your account username and password, or your username and one time webapp password)

Click "root directory" --> "Choose Folder" and then name your file store. This is the name you'll see in the RSpace Gallery.

Now you can click "Add Filestore" and you're done!



