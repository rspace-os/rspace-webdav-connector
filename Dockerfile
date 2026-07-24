FROM rclone/rclone:latest
 
COPY entrypoint.sh /entrypoint.sh
COPY auth_proxy.py /auth_proxy.py
 
RUN chmod +x /entrypoint.sh /auth_proxy.py
 
ENTRYPOINT ["/bin/sh", "/entrypoint.sh"]
 
