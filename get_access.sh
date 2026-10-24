#!/usr/bin/env bash

# Exit immediately if a command exits with a non-zero status
set -e

# ==========================================
# CONFIGURATION
# ==========================================
TARGET_SSID="Your_Target_WiFi_Name"
SPOOF_MAC="00:11:22:33:44:55"
INTERFACE="wlan0"

URL_1="https://example.com"
URL_2="https://example.com"
CHECK_URL="https://example.com"

# ==========================================
# 1. CHECK CURRENT WI-FI SSID
# ==========================================
echo "Checking current Wi-Fi connection..."
# Extracts the SSID of the currently active connection on the interface
CURRENT_SSID=$(nmcli -t -f ACTIVE,SSID dev wifi | grep '^yes:' | cut -d: -f2)

if [ "$CURRENT_SSID" != "$TARGET_SSID" ]; then
    echo "Current SSID ('$CURRENT_SSID') does not match target '$TARGET_SSID'. Exiting."
    exit 1
fi

echo "Successfully verified target SSID: $TARGET_SSID"

# ==========================================
# 2. CHANGE TO SPOOFED MAC ADDRESS
# ==========================================
echo "Bringing interface down to change MAC..."
sudo ip link set "$INTERFACE" down

echo "Changing MAC address to $SPOOF_MAC..."
sudo macchanger -m "$SPOOF_MAC" "$INTERFACE"

echo "Bringing interface back up..."
sudo ip link set "$INTERFACE" up
# Give NetworkManager a few seconds to re-associate
sleep 5 

# ==========================================
# 3. FIRST HTTP REQUEST (GET/POST)
# ==========================================
echo "Sending first HTTP request to $URL_1..."
# Change '-X POST' to '-X GET' if needed. 
# Added -k to ignore SSL cert issues if dealing with a captive portal.
RESPONSE_1=$(curl -s -k -X POST "$URL_1" || echo "Request failed")
echo "Response 1 received."

# ==========================================
# 4. RESTORE PERMANENT MAC ADDRESS
# ==========================================
echo "Bringing interface down to restore permanent MAC..."
sudo ip link set "$INTERFACE" down

echo "Restoring permanent MAC address..."
sudo macchanger -p "$INTERFACE"

echo "Bringing interface back up..."
sudo ip link set "$INTERFACE" up
sleep 5

# ==========================================
# 5. SECOND HTTP REQUEST
# ==========================================
echo "Sending second HTTP request to $URL_2..."
RESPONSE_2=$(curl -s -k -X POST "$URL_2" || echo "Request failed")
echo "Response 2 received."

# ==========================================
# 6. VERIFY KICK-OUT STATUS
# ==========================================
echo "Checking kick-out verification status at $CHECK_URL..."
CHECK_RESPONSE=$(curl -s -k -X GET "$CHECK_URL")

echo "----------------------------------------"
echo "Verification Server Response:"
echo "$CHECK_RESPONSE"
echo "----------------------------------------"

# Example validation logic (Modify "success" to match your actual expected string)
if echo "$CHECK_RESPONSE" | grep -q "success"; then
    echo "🎉 Kick-out script successfully verified!"
else
    echo "⚠️ Warning: Kick-out validation check did not return expected results."
fi

