
# 🛡️ XSS Hijack Lab (Flask)

> A simple XSS + session hijacking lab built with Flask, ready to deploy on Render.

## 🚀 Deployment (Render)
1. Push to GitHub
2. Connect to Render.com
3. Set port: `10000`
4. Auto-build using `Dockerfile`

## 👥 Default Users
| Username | ID (user_id cookie) |
|----------|----------------------|
| hacker   | hacker123id          |
| victim1  | victim1id            |
| victim2  | victim2id            |

## 📦 Features
- ID-based login
- Stored XSS vulnerability
- Session hijacking via `user_id`
- Cookie-based fake session
