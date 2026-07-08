# rspace-webdav-connector
RSpace WebDav connector allows you to connect WebDav compatible resources (Eg. nextcloud) as a institutional filestore.

The connector has only been tested on NextCloud. It is possible to support other WebDav resources but the WebDav paths will need to be modified to allow different ones to be used, this might get added in the future, but for now we are focused on support this tool with nextcloud

# Launching the docker image

Use  ```docker run -d --name rspace-webdav-connector --restart unless-stopped -e NEXTCLOUD_BASE_URL=https://YOUR-NEXTCLOUD.URL -p 2022:2022 -v rspace_wv_keys:/data/keys rspaceops/rspace-webdav-connector:latest```

