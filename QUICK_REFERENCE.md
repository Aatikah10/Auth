# 🚀 FastAPI Auth - Quick Command Reference

## 📋 Complete Setup Commands (Copy & Paste)

### 1️⃣ Initial Setup

```powershell
# Create project folder
mkdir fastapi_auth
cd fastapi_auth

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2️⃣ Install All Dependencies

```powershell
pip install fastapi uvicorn[standard]
pip install prisma
pip install passlib[bcrypt] python-jose[cryptography]
pip install "pydantic[email]"
pip install python-dotenv

# FIX: Install compatible bcrypt version
pip uninstall bcrypt -y
pip install bcrypt==4.1.3
```

### 3️⃣ Initialize Prisma

```powershell
prisma init
```

### 4️⃣ Configure Database

Edit `.env`:

```env
DATABASE_URL="postgresql://postgres:password@localhost:5432/AUTH"
```

Create database in pgAdmin 4 named: **AUTH**

### 5️⃣ Create Schema

Edit `prisma/schema.prisma` - add User model (see COMPLETE_SETUP_GUIDE.md)

### 6️⃣ Run Migration

```powershell
prisma migrate dev --name init
prisma generate
```

### 7️⃣ Create Files

Create these files with code from COMPLETE_SETUP_GUIDE.md:

- `main.py`
- `schemas.py`
- `auth.py`

### 8️⃣ Run Server

```powershell
uvicorn main:app --reload
```

---

## ⚡ Daily Workflow Commands

### Start Working:

```powershell
cd fastapi_auth
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload
```

### After Schema Changes:

```powershell
prisma migrate dev --name <change_description>
```

### Quick Database Push (No Migration):

```powershell
prisma db push
```

---

## 🔧 Common Prisma Commands

| Command                            | Description                      |
| ---------------------------------- | -------------------------------- |
| `prisma init`                      | Initialize Prisma in project     |
| `prisma generate`                  | Generate Prisma Client           |
| `prisma migrate dev --name <name>` | Create & apply migration         |
| `prisma migrate reset`             | Reset database (⚠️ deletes data) |
| `prisma db push`                   | Push schema without migration    |
| `prisma studio`                    | Open database GUI                |

---

## 📦 Requirements.txt

Create `requirements.txt`:

```txt
fastapi==0.115.6
uvicorn[standard]==0.34.0
prisma==0.15.0
passlib==1.7.4
bcrypt==4.1.3
python-jose[cryptography]==3.5.0
pydantic[email]==2.12.5
python-dotenv==1.0.1
```

Install from file:

```powershell
pip install -r requirements.txt
```

---

## 🧪 Test Endpoints (Postman)

### Signup:

```
POST http://127.0.0.1:8000/signup
Body: {"email": "test@example.com", "password": "123", "fullName": "Test"}
```

### Login:

```
POST http://127.0.0.1:8000/login
Body: {"email": "test@example.com", "password": "123"}
```

### Get User (Protected):

```
GET http://127.0.0.1:8000/me
Header: Authorization: Bearer <token>
```

---

## 🚨 Troubleshooting

| Problem                   | Solution                             |
| ------------------------- | ------------------------------------ |
| "prisma not found"        | Activate venv                        |
| 500 error                 | Check bcrypt version (must be 4.1.3) |
| "Database does not exist" | Create database in pgAdmin 4         |
| "Module not found"        | `pip install -r requirements.txt`    |

---

## 📚 Full Documentation

See `COMPLETE_SETUP_GUIDE.md` for detailed explanations!
