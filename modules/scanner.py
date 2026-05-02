import requests

class WebScanner:
    def __init__(self):
        self.sqli_payloads = ["'", "' OR 1=1 --", '" OR "1"="1']
        self.xss_payloads = ["<script>alert('xss')</script>", "<img src=x onerror=alert('xss')>"]

    def scan(self, url):
        results = []
        try:
            for payload in self.sqli_payloads:
                test_url = f"{url}?id={payload}"
                try:
                    res = requests.get(test_url, timeout=5)
                    if "syntax error" in res.text.lower() or "mysql" in res.text.lower():
                        results.append({"type": "SQL Injection", "url": test_url, "status": "Vulnerable"})
                        break
                except Exception:
                    pass
                    
            for payload in self.xss_payloads:
                test_url = f"{url}?q={payload}"
                try:
                    res = requests.get(test_url, timeout=5)
                    if payload in res.text:
                        results.append({"type": "Cross-Site Scripting (XSS)", "url": test_url, "status": "Vulnerable"})
                        break
                except Exception:
                    pass
                    
            if not results:
                results.append({"type": "Basic Checks", "status": "No obvious vulnerabilities found. (This is a basic simulation)"})
                
        except Exception as e:
            results.append({"error": str(e)})
            
        return results
