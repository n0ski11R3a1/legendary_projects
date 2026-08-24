import re
import hashlib
import requests
from bs4 import BeautifulSoup

# Base configuration
TARGET_URL = "http://www.kyawcopier.hotspot.com/login"
USERNAME = "519246"
PASSWORD = ""  # Leave empty "" if testing a blank password

session = requests.Session()

# Step 1: GET the login page to extract the salt challenge
print("[+] Fetching login page...")
response = session.get(TARGET_URL)
html_content = response.text

# Extract the octal string inside hexMD5('\002' + ... + 'CHALLENGE')
# Regex captures everything inside single quotes after the second '+' sign
#match = re.search(r"hexMD5\('\002'\s*\+\s*document\.login\.password\.value\s*\+\s*'([^']+)'\)", html_content)
match = re.search(r"hexMD5\s*\([^)]*?\+\s*'([^']+)'\s*\)", html_content)
if not match:
    raise ValueError("[-] Could not find CHAP challenge salt in page source.")

raw_salt_str = match.group(1)
print(f"[+] Raw challenge extracted: {raw_salt_str}")

# Step 2: Parse JS octal escape sequence (e.g., \140\270) into raw bytes
# JavaScript octal escapes inside strings convert directly to bytes
challenge_bytes = raw_salt_str.encode('latin1').decode('unicode-escape').encode('latin1')

# Step 3: Compute the CHAP-MD5 hash: MD5(\x02 + password + challenge)
payload_bytes = b'\x02' + PASSWORD.encode('utf-8') + challenge_bytes
hashed_password = hashlib.md5(payload_bytes).hexdigest()

print(f"[+] Computed MD5 password hash: {hashed_password}")

# Step 4: Submit the POST request with calculated credentials
post_data = {
    'username': USERNAME,
    'password': hashed_password,
    'dst': '',
    'popup': 'true'
}

print("[+] Sending POST login request...")
post_response = session.post(TARGET_URL, data=post_data)

with open("post_response.txt", "w") as f:
    f.write(post_response.text)
# Step 5: Check response for login errors
soup = BeautifulSoup(post_response.text, 'html.parser')
error_div = soup.find('div', class_='error')

if error_div and error_div.text.strip():
    print(f"[-] Login Failed: {error_div.text.strip()}")
else:
    print("[+] Login successful (or redirected to authenticated portal)!")
