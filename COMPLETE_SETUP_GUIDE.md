# 🚀 FastAPI Authentication - Complete Setup Guide (From Scratch)

## 📋 Prerequisites

- Python 3.8+ installed
- PostgreSQL installed (with pgAdmin 4)
- Postman (for testing)

---

## 📂 Step 1: Create Project Directory

```powershell
# Create and navigate to project folder
mkdir fastapi_auth
cd fastapi_auth
```

---

## 🐍 Step 2: Create Virtual Environment

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# You should see (venv) in your prompt
```

**Note:** Always activate venv before running any commands!

---

## 📦 Step 3: Install Dependencies

```powershell
# Install FastAPI and server
pip install fastapi uvicorn[standard]

# Install Prisma (ORM for database)
pip install prisma

# Install authentication libraries
pip install passlib[bcrypt] python-jose[cryptography]

# Install Pydantic email validator
pip install "pydantic[email]"

# IMPORTANT: Fix bcrypt version compatibility
pip uninstall bcrypt -y
pip install bcrypt==4.1.3

# Install python-dotenv for .env file
pip install python-dotenv
```

---

## 🗄️ Step 4: Initialize Prisma

```powershell
# Initialize Prisma (creates prisma folder and schema.prisma)
prisma init
```

This creates:

- `prisma/schema.prisma` - Database schema file
- `.env` - Environment variables file

---

## ⚙️ Step 5: Configure Database

### 5.1 Update `.env` file:

```env
DATABASE_URL="postgresql://postgres:your_password@localhost:5432/AUTH"
```

**Replace:**

- `postgres` - your PostgreSQL username
- `your_password` - your PostgreSQL password
- `AUTH` - your database name

### 5.2 Create Database in pgAdmin 4:

1. Open pgAdmin 4
2. Right-click **Databases** → **Create** → **Database**
3. Name: `AUTH`
4. Click **Save**

---

## 📝 Step 6: Define Prisma Schema

Edit `prisma/schema.prisma`:

```prisma
// prisma/schema.prisma

generator client {
  provider = "prisma-client-py"
}

datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

model User {
  id        Int      @id @default(autoincrement())
  email     String   @unique
  password  String
  fullName  String?
  createdAt DateTime @default(now())
}
```

---

## 🔄 Step 7: Create and Run Migration

```powershell
# Reset database (if needed - drops all data)
prisma migrate reset --force

# Create initial migration
prisma migrate dev --name init

# Generate Prisma Client
prisma generate
```

**What this does:**

- Creates migration files in `prisma/migrations/`
- Creates User table in database
- Generates Python Prisma Client

---

## 🔧 Step 8: Create Project Files

### 8.1 Create `schemas.py` (Pydantic Models):

```python
from pydantic import BaseModel, EmailStr
from typing import Optional

class Signup(BaseModel):
    email: EmailStr
    password: str
    fullName: Optional[str] = None

class Login(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    fullName: Optional[str] = None

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
```

### 8.2 Create `auth.py` (Authentication Logic):

```python
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta
from fastapi import HTTPException, status

SECRET_KEY = "change-this-to-a-secure-random-key"
ALGO = "HS256"
EXPIRE_MIN = 60

pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_pw(pw: str) -> str:
    return pwd.hash(pw)

def verify_pw(raw: str, hashed: str) -> bool:
    return pwd.verify(raw, hashed)

def create_token(user_id: int):
    exp = datetime.utcnow() + timedelta(minutes=EXPIRE_MIN)
    payload = {"sub": str(user_id), "exp": exp}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGO)

def decode_token(token: str) -> int:
    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=[ALGO])
        return int(data.get("sub"))
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )
```

### 8.3 Create `main.py` (FastAPI App):

```python
from fastapi import FastAPI, Depends, HTTPException, status
from prisma import Prisma
import schemas
from auth import hash_pw, verify_pw, create_token, decode_token
from fastapi.security import OAuth2PasswordBearer

db = Prisma()
app = FastAPI()

oauth2 = OAuth2PasswordBearer(tokenUrl="login")

@app.on_event("startup")
async def startup():
    await db.connect()

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()


@app.post("/signup", response_model=schemas.UserOut, status_code=201)
async def signup(data: schemas.Signup):
    existing = await db.user.find_unique(where={"email": data.email})
    if existing:
        raise HTTPException(400, "Email exists")

    user = await db.user.create(
        data={
            "email": data.email,
            "password": hash_pw(data.password),
            "fullName": data.fullName
        }
    )
    return user


@app.post("/login", response_model=schemas.Token)
async def login(data: schemas.Login):
    user = await db.user.find_unique(where={"email": data.email})
    if not user:
        raise HTTPException(401, "Invalid credentials")

    if not verify_pw(data.password, user.password):
        raise HTTPException(401, "Invalid credentials")

    token = create_token(user.id)
    return {"access_token": token}


async def get_current_user(token: str = Depends(oauth2)):
    user_id = decode_token(token)
    user = await db.user.find_unique(where={"id": user_id})
    if not user:
        raise HTTPException(401, "User not found")
    return user


@app.get("/me", response_model=schemas.UserOut)
async def me(user=Depends(get_current_user)):
    return user
```

---

## 🚀 Step 9: Run the Server

```powershell
# Make sure venv is activated (you should see (venv))
uvicorn main:app --reload
```

**Output should show:**

```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

**Server is now running!** Keep this terminal open.

---

## 🧪 Step 10: Test with Postman

### Test 1: Signup

```
POST http://127.0.0.1:8000/signup
Content-Type: application/json

Body:
{
  "email": "john@example.com",
  "password": "password123",
  "fullName": "John Doe"
}

Expected Response (201):
{
  "id": 1,
  "email": "john@example.com",
  "fullName": "John Doe"
}
```

### Test 2: Login

```
POST http://127.0.0.1:8000/login
Content-Type: application/json

Body:
{
  "email": "john@example.com",
  "password": "password123"
}

Expected Response (200):
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Test 3: Get Current User (Protected Route)

```
GET http://127.0.0.1:8000/me
Authorization: Bearer <paste_access_token_here>

Expected Response (200):
{
  "id": 1,
  "email": "john@example.com",
  "fullName": "John Doe"
}
```

---

## 📁 Final Project Structure

```
fastapi_auth/
├── venv/                      # Virtual environment
├── prisma/
│   ├── migrations/            # Migration history
│   │   └── 20251209_init/
│   │       └── migration.sql
│   └── schema.prisma          # Database schema
├── .env                       # Environment variables
├── main.py                    # FastAPI application
├── schemas.py                 # Pydantic models
├── auth.py                    # Authentication logic
└── .gitignore                 # Git ignore file
```

---

## 🔄 Common Commands Reference

### Virtual Environment:

```powershell
# Activate venv
.\venv\Scripts\Activate.ps1

# Deactivate venv
deactivate
```

### Prisma:

```powershell
# Generate Prisma Client (after schema changes)
prisma generate

# Create migration (development)
prisma migrate dev --name <migration_name>

# Push schema without migration (quick prototyping)
prisma db push

# Reset database (WARNING: deletes all data)
prisma migrate reset
```

### Running Server:

```powershell
# Run with auto-reload (development)
uvicorn main:app --reload

# Run in production
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Installing Packages:

```powershell
# Install single package
pip install <package_name>

# Install from requirements.txt
pip install -r requirements.txt

# Save current packages
pip freeze > requirements.txt
```

---

## 📝 Create requirements.txt

```txt
fastapi==0.115.6
uvicorn[standard]==0.34.0
prisma==0.15.0
passlib==1.7.4
bcrypt==4.1.3
python-jose[cryptography]==3.5.0
pydantic==2.12.5
pydantic[email]==2.12.5
python-dotenv==1.0.1
```

**To install from this file:**

```powershell
pip install -r requirements.txt
```

---

## 🎯 Quick Start (If Already Set Up)

```powershell
# 1. Navigate to project
cd fastapi_auth

# 2. Activate venv
.\venv\Scripts\Activate.ps1

# 3. Run server
uvicorn main:app --reload
```

---

## 🐛 Troubleshooting

### Issue: "prisma: command not found"

**Solution:** Make sure venv is activated

### Issue: 500 Internal Server Error

**Solution:** Check bcrypt version - must be 4.1.3

```powershell
pip install bcrypt==4.1.3 --force-reinstall
```

### Issue: "Database does not exist"

**Solution:** Create database in pgAdmin 4 and check .env file

### Issue: "Module not found"

**Solution:** Make sure venv is activated and all packages installed

```powershell
pip install -r requirements.txt
```

---

## ✅ Verification Checklist

Before testing:

- [ ] PostgreSQL is running
- [ ] Database "AUTH" exists in pgAdmin 4
- [ ] Virtual environment is activated `(venv)`
- [ ] All dependencies installed
- [ ] `.env` file has correct DATABASE_URL
- [ ] Migration has been run
- [ ] Uvicorn server is running
- [ ] Server accessible at http://127.0.0.1:8000/docs

---

**🎉 You're all set! Your FastAPI authentication API is ready!**

For detailed guides, see:

- `POSTMAN_GUIDE.md` - API testing guide
- `MIGRATION_GUIDE.md` - Database migrations
- `PGADMIN_GUIDE.md` - Viewing data in pgAdmin
