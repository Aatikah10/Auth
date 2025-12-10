# FastAPI Auth - Quick Reference for Postman

## 🚀 Base URL

```
http://127.0.0.1:8000
```

---

## 1️⃣ SIGNUP - Create New User

### Request

```
POST http://127.0.0.1:8000/signup
Content-Type: application/json
```

### Body

```json
{
  "email": "john.doe@example.com",
  "password": "myPassword123",
  "fullName": "John Doe"
}
```

### Response (201 Created)

```json
{
  "id": 1,
  "email": "john.doe@example.com",
  "fullName": "John Doe"
}
```

---

## 2️⃣ LOGIN - Get Access Token

### Request

```
POST http://127.0.0.1:8000/login
Content-Type: application/json
```

### Body

```json
{
  "email": "john.doe@example.com",
  "password": "myPassword123"
}
```

### Response (200 OK)

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwiZXhwIjoxNzMzNzYyNDAwfQ.abc123...",
  "token_type": "bearer"
}
```

**⚠️ IMPORTANT:** Copy the `access_token` value - you'll need it for protected routes!

---

## 3️⃣ GET ME - Get Current User (Protected)

### Request

```
GET http://127.0.0.1:8000/me
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### Response (200 OK)

```json
{
  "id": 1,
  "email": "john.doe@example.com",
  "fullName": "John Doe"
}
```

---

## 📝 How to Use in Postman

### Step-by-Step:

1. **Import Collection**

   - Open Postman
   - Click Import → Select `FastAPI_Auth.postman_collection.json`

2. **Test Signup**

   - Open "1. Signup (Create User)" request
   - Click Send
   - Verify you get 201 response

3. **Test Login**

   - Open "2. Login (Get Token)" request
   - Click Send
   - Token is automatically saved!

4. **Test Protected Route**
   - Open "3. Get Current User (Protected)" request
   - Click Send (token is already in Authorization header)
   - Verify you get your user data

---

## 🎨 Postman Tips

### Setting Authorization Header Manually

1. Go to **Headers** tab
2. Add new header:
   - Key: `Authorization`
   - Value: `Bearer <paste_your_token_here>`

### Using Collection Variables

- The collection automatically saves your token
- View saved token: Click collection → Variables tab
- Token is used automatically in protected requests

---

## ✅ Success Indicators

- ✅ **Signup:** Returns 201 with user data (no password)
- ✅ **Login:** Returns 200 with access_token
- ✅ **Get Me:** Returns 200 with user data when token is valid
- ❌ **Get Me without token:** Returns 401 Unauthorized

---

## 🔑 Security Notes

- Password is **never** returned in responses
- Tokens expire after **60 minutes**
- Each user gets a unique JWT token
- Token contains encrypted user ID

---

**Happy Testing! 🎉**
