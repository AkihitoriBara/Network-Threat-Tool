import tkinter as tk
from tkinter import messagebox, scrolledtext
import re
import threading
import time

class ThreatAnalyzerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Network Threat Identification Tool")
        self.root.geometry("650x550")
        self.root.configure(bg="#2c3e50")
        
        title = tk.Label(root, text="Threat Identification Analyzer", font=("Helvetica", 16, "bold"), bg="#2c3e50", fg="white")
        title.pack(pady=10)

        # Main frame
        frame = tk.Frame(root, bg="#34495e")
        frame.pack(pady=10, padx=20, fill="both", expand=True)

        # Phishing Check
        tk.Label(frame, text="1. Phishing URL Analyzer", font=("Helvetica", 12, "bold"), bg="#34495e", fg="#1abc9c").pack(anchor="w", pady=(10, 0), padx=10)
        self.url_entry = tk.Entry(frame, width=60, font=("Helvetica", 10))
        self.url_entry.pack(pady=5, padx=10)
        self.url_entry.insert(0, "http://secure-login-update-account.com")
        tk.Button(frame, text="Analyze URL", command=self.analyze_phishing, bg="#1abc9c", fg="white", width=20).pack(pady=5)

        # Malware / Password Threat Check
        tk.Label(frame, text="2. Password Vulnerability Check (Malware/Brute-force)", font=("Helvetica", 12, "bold"), bg="#34495e", fg="#e74c3c").pack(anchor="w", pady=(10, 0), padx=10)
        self.pass_entry = tk.Entry(frame, show="*", width=60, font=("Helvetica", 10))
        self.pass_entry.pack(pady=5, padx=10)
        tk.Button(frame, text="Check Password Strength", command=self.check_password, bg="#e74c3c", fg="white", width=20).pack(pady=5)

        # DDoS Simulation Info
        tk.Label(frame, text="3. DDoS Attack Simulator (Conceptual)", font=("Helvetica", 12, "bold"), bg="#34495e", fg="#f39c12").pack(anchor="w", pady=(10, 0), padx=10)
        tk.Button(frame, text="Run Local DDoS Test", command=self.simulate_ddos, bg="#f39c12", fg="white", width=20).pack(pady=5)

        # Log Output
        self.log_area = scrolledtext.ScrolledText(frame, height=10, font=("Courier", 10))
        self.log_area.pack(pady=15, padx=10, fill="both", expand=True)
        self.log("System Initialized. Ready for analysis.")

    def log(self, message):
        self.log_area.insert(tk.END, message + "\n")
        self.log_area.see(tk.END)

    def analyze_phishing(self):
        url = self.url_entry.get()
        if not url:
            messagebox.showwarning("Input Error", "Please enter a URL")
            return
        
        self.log(f"\n[*] Analyzing URL: {url}")
        suspicious_keywords = ['login', 'update', 'secure', 'account', 'verify', 'bank', 'paypal', 'admin']
        
        score = 0
        if not url.startswith("https"):
            self.log("[-] Warning: URL does not use HTTPS (Insecure Data Transmission).")
            score += 2
        else:
            self.log("[+] Info: URL uses HTTPS encryption.")
            
        if len(url) > 60:
            self.log("[-] Warning: URL is suspiciously long.")
            score += 1

        if url.count('-') > 2:
            self.log("[-] Warning: URL contains multiple hyphens (Common trick in phishing domains).")
            score += 1

        for word in suspicious_keywords:
            if word in url.lower():
                self.log(f"[-] Warning: Found suspicious keyword '{word}'.")
                score += 1

        if score == 0:
            self.log("[+] STATUS: URL looks relatively safe.")
        elif score <= 2:
            self.log("[!] STATUS: URL is slightly suspicious. Proceed with caution.")
        else:
            self.log("[!!!] STATUS: HIGH RISK! URL is highly likely to be a phishing attempt!")

    def check_password(self):
        pwd = self.pass_entry.get()
        if not pwd:
            messagebox.showwarning("Input Error", "Please enter a password")
            return
        
        self.log(f"\n[*] Analyzing Password Vulnerability...")
        if len(pwd) < 8:
            self.log("[-] Weak: Password is too short. Highly vulnerable to dictionary/brute-force attacks.")
        elif not re.search("[a-z]", pwd) or not re.search("[A-Z]", pwd) or not re.search("[0-9]", pwd):
            self.log("[-] Moderate: Lacks complexity. Mix uppercase, lowercase, and numbers to improve security.")
        elif not re.search("[_@$#%^&*!]", pwd):
            self.log("[-] Good: Secure against basic attacks, but missing special characters for maximum safety.")
        else:
            self.log("[+] Strong: Password is highly secure and resistant to brute-force techniques.")

    def simulate_ddos(self):
        self.log("\n[*] Initiating Local DDoS Simulation...")
        self.log("[-] Target: Localhost (127.0.0.1)")
        self.log("[-] Note: This is a safe, visual simulation demonstrating a volumetric packet flood attack.")
        
        def run_sim():
            for i in range(1, 26):
                self.log(f"[+] Sending flood packet {i}/25 to target server...")
                time.sleep(0.05)
                if i == 10:
                    self.log("[!] Server response time increasing significantly due to traffic spike (Simulated)")
                if i == 18:
                    self.log("[!!!] Server resources exhausted. Dropping legitimate packets (Simulated)")
                if i == 24:
                    self.log("[!!!] Target server crashed. Denial of Service achieved.")
            self.log("[*] Simulation Complete. In real-world attacks, botnets send millions of such packets per second.")
            
        # Run in a separate thread so it doesn't freeze the GUI
        threading.Thread(target=run_sim).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = ThreatAnalyzerApp(root)
    root.mainloop()
