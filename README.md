
A simple Python script to perform subdomain enumeration using a local wordlist and DNS resolution.

--------------------
DESCRIPTION
--------------------

This script reads potential subdomains from a wordlist (subdomains.txt), appends them to a target domain, and attempts to resolve them to IP addresses using DNS lookups. Successfully resolved subdomains are saved in a results file.

--------------------
REQUIREMENTS
--------------------

- Python 3.x
- Internet connection (to resolve domains)
- A file named 'subdomains.txt' in the same directory (wordlist)

--------------------
USAGE
--------------------

1. Make sure `subdomain_enum.py` and `subdomains.txt` are in the same folder.
2. Run the script:

    python subdomain_enum.py

3. Enter your target domain when prompted (e.g., example.com).
4. Results will be printed on screen and saved to `discovered_subdomains.txt`.

--------------------
INPUT FILE FORMAT
--------------------

- File: subdomains.txt
- Each subdomain should be on a separate line. Example:

    www
    mail
    blog
    admin

--------------------
OUTPUT
--------------------

- File: discovered_subdomains.txt
- Format: [subdomain] -> [IP address]
- Example line:

    [+] Found: blog.example.com -> 93.184.216.34

--------------------
FEATURES
--------------------

- Lightweight and easy to use
- Uses only built-in Python libraries
- Automatically writes results to file

--------------------
NOTES
--------------------

- Subdomains that do not resolve will be silently ignored.
- The script skips subdomains that cause DNS resolution errors.
- Works best with a good wordlist.

--------------------
PROJECT STRUCTURE
--------------------

.
├── subdomain_enum.py
├── subdomains.txt        # Your input wordlist
└── discovered_subdomains.txt  # Output file generated

