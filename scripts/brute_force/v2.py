import re
import hashlib
import requests
from bs4 import BeautifulSoup

# Configuration
TARGET_URL = "http://www.kyawcopier.hotspot.com/login"
USERNAME = "519246"
PASSWORD = ""  # Leave blank based on your successful test

session = requests.Session()
# Spoofing the User-Agent to match your browser exactly
session.headers.update({
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:140.0) Gecko/20100101 Firefox/140.0"
})

print("[+] Fetching login page to initialize session and retrieve challenges...")
response = session.get(TARGET_URL)
html_content = response.text

# Regex extracts Group 1 (CHAP ID) and Group 2 (Challenge)
match = re.search(r"hexMD5\('([^']+)'\s*\+\s*document\.login\.password\.value\s*\+\s*'([^']+)'\)", html_content)

if not match:
    raise ValueError("[-] Could not parse the CHAP ID or challenge string from the HTML.")

chap_id_str = match.group(1)
challenge_str = match.group(2)

print(f"[+] Extracted CHAP ID: {chap_id_str}")
print(f"[+] Extracted Challenge: {challenge_str}")

# Convert octal escape sequences into raw bytes
chap_id_bytes = chap_id_str.encode('latin1').decode('unicode-escape').encode('latin1')
challenge_bytes = challenge_str.encode('latin1').decode('unicode-escape').encode('latin1')

# Compute the CHAP-MD5 hash
payload_bytes = chap_id_bytes + PASSWORD.encode('utf-8') + challenge_bytes
hashed_password = hashlib.md5(payload_bytes).hexdigest()

print(f"[+] Computed MD5 Hash: {hashed_password}")

# Submit the POST request using the exact same session
post_data = {
    'username': USERNAME,
    'password': hashed_password,
    'dst': '',
    'popup': 'true'
}

print("[+] Sending authenticated POST request...")
post_response = session.post(TARGET_URL, data=post_data)

# Verify the result
soup = BeautifulSoup(post_response.text, 'html.parser')
error_div = soup.find('div', class_='error')

if error_div and error_div.text.strip():
    print(f"[-] Login Failed: {error_div.text.strip()}")
else:
    print("[+] Login Successful!")
