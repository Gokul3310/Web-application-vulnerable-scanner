import requests
from urllib.parse import urljoin

# Test only websites you own or have permission to test
target = input("Enter target URL (e.g. http://testphp.vulnweb.com): ")

payloads = ["'", "<script>alert(1)</script>"]

def check_sql_injection(url):
    for payload in payloads[:1]:
        test_url = f"{url}?id={payload}"
        try:
            res = requests.get(test_url, timeout=5)
            errors = ["sql syntax", "mysql", "syntax error", "unclosed quotation"]
            if any(e in res.text.lower() for e in errors):
                print(f"[!] Possible SQL Injection: {test_url}")
                return
        except Exception as e:
            print(f"[-] Error: {e}")
    print("[+] No SQL Injection found")

def check_xss(url):
    payload = payloads[1]
    test_url = f"{url}?q={payload}"
    try:
        res = requests.get(test_url, timeout=5)
        if payload in res.text:
            print(f"[!] Possible XSS: {test_url}")
        else:
            print("[+] No XSS found")
    except Exception as e:
        print(f"[-] Error: {e}")

def check_headers(url):
    try:
        res = requests.get(url, timeout=5)
        headers = ["X-Frame-Options", "Content-Security-Policy", "X-XSS-Protection"]
        for h in headers:
            if h not in res.headers:
                print(f"[!] Missing Security Header: {h}")
            else:
                print(f"[+] Header Present: {h}")
    except Exception as e:
        print(f"[-] Error: {e}")

print(f"\nScanning {target}...\n")
check_sql_injection(target)
check_xss(target)
check_headers(target)
print("\nScan Completed.")
