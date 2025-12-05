# FFUF Proxy Rotator 🚀

**FFUF Proxy Rotator** is a lightweight MITM proxy that automatically rotates upstream proxies  
when your IP gets blocked during fuzzing with **ffuf** (403, 429, Cloudflare blocks, captcha pages, etc.).

Perfect for:
- Bug bounty
- Hackathons
- CTF web challenges
- Bypassing IP bans during heavy fuzzing

---

## 🔥 Features
- Automatic proxy rotation when detecting:
  - `403 Forbidden`
  - `429 Too Many Requests`
  - Cloudflare block / captcha pages
- ffuf continues fuzzing **without interruption**
- Works as a local HTTP MITM proxy
- Easy-to-modify Python code
- Runs on `127.0.0.1:8080`

---

## 📦 Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

### 1. Start the proxy rotator:
```bash
python3 src/ffuf_proxy.py
```

### 2. Run ffuf through the local proxy:
```bash
ffuf -u https://target.com/FUZZ \
     -w wordlist.txt \
     --proxy http://127.0.0.1:8080
```

If the server blocks your IP, the rotator will switch to the next proxy  
and ffuf will continue fuzzing seamlessly.

---

## ⚙️ Configure Proxy List

Edit inside `src/ffuf_proxy.py`:

```python
PROXIES = [
    "http://proxy1:port",
    "http://proxy2:port",
    "http://proxy3:port"
]
```

Supports:
- HTTP/HTTPS proxies  
- Mobile proxies  
- TOR (`socks5://127.0.0.1:9050`)  
- Residential proxies  

---

## 🧩 Example Auto-Run Script (bash)
```bash
python3 src/ffuf_rotator.py &
sleep 1
ffuf -u https://example.com/FUZZ \
     -w wordlist.txt \
     --proxy http://127.0.0.1:8080
```

---

## ⭐ If you like this project, consider leaving a star!

