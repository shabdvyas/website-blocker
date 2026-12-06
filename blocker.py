"""Website Blocker — by Shabd Vyas. Run as administrator/root."""
import sys

HOSTS = "C:\\Windows\\System32\\drivers\\etc\\hosts" if sys.platform == "win32" else "/etc/hosts"
REDIRECT = "127.0.0.1"

def block(sites):
    with open(HOSTS, "a") as f:
        for site in sites:
            f.write(f"{REDIRECT} {site}\n")
    print("Blocked:", ", ".join(sites))

def unblock(sites):
    lines = open(HOSTS).readlines()
    with open(HOSTS, "w") as f:
        for line in lines:
            if not any(site in line for site in sites):
                f.write(line)
    print("Unblocked:", ", ".join(sites))

if __name__ == "__main__":
    if len(sys.argv) >= 3:
        (block if sys.argv[1] == "block" else unblock)(sys.argv[2:])
    else:
        print("Usage: python blocker.py block youtube.com instagram.com")
