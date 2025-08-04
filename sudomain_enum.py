# subdomain_enum.py
import socket
import os

# === Get input ===
domain = input("Enter the target domain (e.g. example.com): ").strip()
wordlist_path = "subdomains.txt"

# === Check if wordlist exists ===
if not os.path.exists(wordlist_path):
    print("❌ 'wordlist' file not found in the current directory.")
    exit()

# === Read wordlist ===
with open(wordlist_path, "r") as f:
    subdomains = f.read().splitlines()

print(f"\n🔍 Enumerating subdomains for: {domain}\n")

# === Prepare output file ===
output_file = "discovered_subdomains.txt"
with open(output_file, "w", encoding="utf-8") as out:

    for sub in subdomains:
        url = f"{sub}.{domain}"
        try:
            ip = socket.gethostbyname(url)
            result = f"[+] Found: {url} -> {ip}"

            print(result)
            out.write(result + "\n")
        except socket.gaierror:
            pass  # subdomain does not exist / resolve

print(f"\n✅ Results saved to: {output_file}")
