# 🔍 How to Find Your Table in pgAdmin 4

## ✅ **CONFIRMED: Table Exists!**

The `User` table **IS in your database**. You just need to see it in pgAdmin 4.

---

## 📋 **Step-by-Step Guide:**

### **Option 1: Navigate Through the Tree** (Recommended)

1. **Open pgAdmin 4**

2. **Expand the tree on the left:**

   ```
   Servers
   ├── PostgreSQL 17 (or your version)
       └── Databases (16)
           └── AUTH  ← YOUR DATABASE
               └── Schemas (3)
                   └── public
                       └── Tables (1)
                           └── User  ← YOUR TABLE IS HERE!
   ```

3. **If you don't see it:**

   - Right-click on **"Tables"**
   - Click **"Refresh"** (or press F5)

4. **View the data:**
   - Right-click on **"User"** table
   - Select **"View/Edit Data"** → **"All Rows"**

---

### **Option 2: Use Query Tool** (Faster)

1. **In pgAdmin 4:**

   - Right-click on database **"AUTH"**
   - Select **"Query Tool"**

2. **Run this query:**

   ```sql
   -- View all your data
   SELECT * FROM "User";
   ```

3. **Or check table structure:**

   ```sql
   -- See table columns
   \d "User"

   -- Or use SQL:
   SELECT
       column_name,
       data_type,
       is_nullable
   FROM information_schema.columns
   WHERE table_name = 'User'
   ORDER BY ordinal_position;
   ```

---

## 🚨 **Troubleshooting:**

### **Can't find "AUTH" database?**

✅ **Check connection:**

- Make sure you're connected to the right PostgreSQL server
- Server should be running on `localhost:5432`

### **Can't see "public" schema?**

✅ **Expand the tree:**

- Click the ▶ arrow next to "Schemas"
- Click the ▶ arrow next to "public"

### **Tables folder is empty?**

✅ **Refresh:**

- Right-click on "Tables" → "Refresh"
- Or right-click "AUTH" database → "Refresh"

### **Table shows 0 rows?**

✅ **That's correct!**

- You haven't created any users yet
- Test with Postman to add users

---

## 🎯 **Quick Test - Add a User:**

### **Via Postman:**

```
POST http://127.0.0.1:8000/signup

Body (JSON):
{
  "email": "john@example.com",
  "password": "password123",
  "fullName": "John Doe"
}
```

### **Then in pgAdmin 4:**

```sql
SELECT * FROM "User";
```

You should see your new user! 🎉

---

## 📊 **Expected Table Structure:**

| Column    | Type         | Nullable | Default           |
| --------- | ------------ | -------- | ----------------- |
| id        | integer      | NOT NULL | Auto-increment    |
| email     | text         | NOT NULL | -                 |
| password  | text         | NOT NULL | -                 |
| fullName  | text         | NULL     | -                 |
| createdAt | timestamp(3) | NOT NULL | CURRENT_TIMESTAMP |

**Constraints:**

- Primary Key: `id`
- Unique Index: `email`

---

## 💡 **Pro Tips:**

1. **Auto-refresh pgAdmin 4:**

   - File → Preferences → Query Tool
   - Enable "Auto refresh" if available

2. **Keyboard shortcuts:**

   - `F5` - Refresh
   - `Alt+Shift+Q` - Query Tool

3. **SQL queries are case-sensitive for table names:**
   - ✅ Correct: `SELECT * FROM "User";`
   - ❌ Wrong: `SELECT * FROM user;` (won't work)

---

## ✅ **Summary:**

Your table **IS THERE!** Just:

1. Open pgAdmin 4
2. Navigate to: **Servers → PostgreSQL → Databases → AUTH → Schemas → public → Tables**
3. Right-click "Tables" → "Refresh"
4. You'll see: **User** table

**Need help? The table structure is:**

- Database: `AUTH`
- Schema: `public`
- Table: `User`
- Rows: 0 (currently empty)

---

**Once you see it, test by creating a user via your API, then refresh pgAdmin to see the data!** 🚀
