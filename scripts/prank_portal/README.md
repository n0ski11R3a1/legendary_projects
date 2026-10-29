# Harmless Wi-Fi prank page

This is a mobile-friendly joke page. It does not ask for or collect credentials or change network settings. The local server redirects the root address and several common connectivity-check paths to the prank page; whether a device shows a captive-portal prompt depends on its operating system and network configuration.

## Customize the background

Put your own image in this folder and name it `background.jpg`. The page uses a dark overlay so its text stays readable. If the file is absent, a dark gradient is used instead.

## Serve it from Termux

1. Connect your phone to the internet if needed, then install Python in Termux:

   ```sh
   pkg install python
   ```

2. Save `index.html` and optionally `background.jpg` in the same folder on the phone.
3. In Termux, change into that folder and run:

   ```sh
   python server.py
   ```

4. On a device you have permission to share the page with, open a browser and visit `http://PHONE_HOTSPOT_ADDRESS:8080`. The server redirects the root address and common connectivity-check requests to the prank page. Find the phone's hotspot address in Android's hotspot/network details; it varies by device.

This only affects requests that reach this server; it does not intercept general browsing. The server only makes `index.html` and the optional `background.jpg` available; other paths return 404.
