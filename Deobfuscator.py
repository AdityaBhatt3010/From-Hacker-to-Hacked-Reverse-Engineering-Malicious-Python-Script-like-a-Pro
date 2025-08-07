import base64

obfuscated_data = b''  # reversed Base64-encoded payload

# Step 1: Reverse the string
reversed_data = obfuscated_data[::-1]

# Step 2: Base64 Decode
try:
    decoded_bytes = base64.b64decode(reversed_data)
    decoded_text = decoded_bytes.decode('utf-8', errors='replace')
    print(decoded_text)
except Exception as e:
    print(f"[!] Error decoding: {e}")
