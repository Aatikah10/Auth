# 📮 Postman Testing Guide - FastAPI Authentication

## Quick Setup

### Import Collection

1. Open Postman
2. Click **Import** (top left)
3. Select `FastAPI_Auth.postman_collection.json`
4. Click **Import**

---

## 🧪 Testing Workflow

### Step 1: Signup (Create User)

**Endpoint:** `POST http://127.0.0.1:8000/signup`

**Body (JSON):**

```json
{
  "email": "test@example.com",
  "password": "password123",
  "fullName": "Test User"
}
```

**Expected Response (201 Created):**

```json
{
  "id": 1,
  "email": "test@example.com",
  "fullName": "Test User"
}
```

---

### Step 2: Login (Get Token)

**Endpoint:** `POST http://127.0.0.1:8000/login`

**Body (JSON):**

```json
{
  "email": "test@example.com",
  "password": "password123"
}
```

**Expected Response (200 OK):**

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Note:** The collection will automatically save the `access_token` for you!

---

### Step 3: Get Current User (Protected Route)

**Endpoint:** `GET http://127.0.0.1:8000/me`

**Headers:**

```
Authorization: Bearer <your_access_token>
```

**Expected Response (200 OK):**

```json
{
  "id": 1,
  "email": "test@example.com",
  "fullName": "Test User"
}
```

**Note:** Token is automatically added from Step 2!

---

## 🔧 Manual Testing (Without Collection)

### 1. Signup

```bash
Method: POST
URL: http://127.0.0.1:8000/signup
Headers:
  Content-Type: application/json
Body:
  {
    "email": "user@example.com",
    "password": "securepass123",
    "fullName": "John Doe"
  }
```

### 2. Login

```bash
Method: POST
URL: http://127.0.0.1:8000/login
Headers:
  Content-Type: application/json
Body:
  {
    "email": "user@example.com",
    "password": "securepass123"
  }
```

### 3. Get Current User

```bash
Method: GET
URL: http://127.0.0.1:8000/me
Headers:
  Authorization: Bearer YOUR_TOKEN_HERE
```

---

## ❌ Common Errors

### 400 Bad Request - "Email exists"

- **Cause:** Email already registered
- **Solution:** Use a different email or login instead

### 401 Unauthorized - "Invalid credentials"

- **Cause:** Wrong email or password
- **Solution:** Check your credentials

### 401 Unauthorized - "Invalid token"

- **Cause:** Token expired or malformed
- **Solution:** Login again to get a new token

### 422 Unprocessable Entity

- **Cause:** Invalid email format
- **Solution:** Use valid email format (e.g., user@example.com)

---

## 🎯 Testing Tips

1. **Test Signup First** - Create a user before trying to login
2. **Save the Token** - After login, copy the `access_token` value
3. **Use Bearer Prefix** - Authorization header must be: `Bearer <token>`
4. **Token Expiration** - Tokens expire after 60 minutes (re-login if needed)
5. **Check Server** - Make sure `uvicorn main:app --reload` is running

---

## 🌐 Alternative: Use FastAPI Swagger UI

Visit: **http://127.0.0.1:8000/docs**

1. Click on any endpoint
2. Click **Try it out**
3. Fill in the request body
4. Click **Execute**
5. For protected routes, click **Authorize** button first and enter: `Bearer <your_token>`

---

## 📊 Collection Variables

The Postman collection uses these variables:

- `base_url` - http://127.0.0.1:8000 (can be changed for production)
- `access_token` - Automatically saved after login

To view/edit variables:

1. Click on collection name
2. Go to **Variables** tab
