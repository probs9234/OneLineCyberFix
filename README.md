# 🔒 OneLineCyberFix – From @coder_probs Reel #1

[![GitHub stars](https://img.shields.io/github/stars/coder_probs/OneLineCyberFix?style=social)](https://github.com/coder_probs/OneLineCyberFix)
[![Instagram](https://img.shields.io/badge/Follow-@coder__probs-E4405F?style=for-the-badge&logo=instagram)](https://www.instagram.com/coder_probs/)

> **The 1-line password hash that stops 99% of database leaks.**  
> Made for the 10K family challenge 🚀

---

## 🛑 The Vulnerability
Most beginners store passwords as **Plain Text**. If your database leaks, every user account is compromised.

```python
# ❌ DANGEROUS: Storing plain text
db.save(username, password)
```

## ✅ THE 1-LINE FIX
Hash your passwords before they even touch the database.

```python
# ✅ SECURE: 1-line SHA-256 Hash
hashed_password = hashlib.sha256(password.encode()).hexdigest()
```

---

## 🚀 How to Use (Code Snippets)

### 🐍 Python (Flask)
Located in `python/flask_secure_login.py`
```python
import hashlib
secure_password = hashlib.sha256(password.encode()).hexdigest()
```

### ☕ Java (Spring Boot)
Located in `java/SecureLogin.java`
```java
String securePassword = new BCryptPasswordEncoder().encode(password);
```

### 🟢 Node.js (Express)
Located in `nodejs/secure-login.js`
```javascript
const hashedPassword = await bcrypt.hash(password, 10);
```

---

## 🛡️ Pro-Level Fix (Salt + Bcrypt)
For maximum security, use `bcrypt` which adds a unique "salt" to every password:
- Check out `advanced/salted_hash.py` for the full code.
- Prevents Rainbow Table attacks 🌈

---

## 🔥 Try it Now!
**Copy-Paste this into your project:**

```bash
# Python
pip install flask bcrypt
# Node.js
npm install express bcrypt
```

---

## 📢 Join the Movement
Follow **[@coder_probs](https://www.instagram.com/coder_probs/)** on Instagram for daily cyber + coding hacks.

**Next reel drops tomorrow 🔥**
Comment **CODE** on the reel to get more repos!

---
*Made with ❤️ by @coder_probs for the coding community.*
