# 🗄️ Database Migration Guide - Prisma

## ✅ Migration Complete!

Your database has been successfully reset and migrated with the initial schema.

---

## 📊 Current Database State

**Migration Applied:** `20251209160349_init`

**Tables Created:**

- ✅ `User` table with:
  - `id` (Primary Key, Auto-increment)
  - `email` (Unique, Required)
  - `password` (Required)
  - `fullName` (Optional)
  - `createdAt` (Timestamp, Default: now)

**Database Status:** ✅ Connected and Ready

---

## 🔄 Migration Commands Reference

### **Development Workflow**

#### 1. **Create and Apply Migration**

```powershell
prisma migrate dev --name <migration_name>
```

**Example:**

```powershell
prisma migrate dev --name add_user_avatar
```

- Creates a new migration file
- Applies it to the database
- Generates Prisma Client

#### 2. **Reset Database (Development Only)**

```powershell
prisma migrate reset
```

- ⚠️ **WARNING:** Deletes ALL data
- Drops the database
- Re-applies all migrations
- Seeds the database (if you have a seed script)

#### 3. **Apply Pending Migrations**

```powershell
prisma migrate deploy
```

- Use in **production**
- Applies pending migrations without prompts

#### 4. **Check Migration Status**

```powershell
prisma migrate status
```

- Shows which migrations are applied
- Shows pending migrations

---

## 🆚 `prisma migrate` vs `prisma db push`

### **`prisma migrate dev`** (Recommended for Production)

- ✅ Creates migration history files
- ✅ Version controlled (Git)
- ✅ Rollback possible
- ✅ Team collaboration friendly
- ✅ Safe for production

### **`prisma db push`** (Quick Prototyping)

- ⚠️ No migration files
- ⚠️ No history tracking
- ⚠️ Cannot rollback
- ✅ Fast for experimenting
- ❌ **DO NOT use in production**

---

## 📝 Common Migration Scenarios

### **Adding a New Field**

1. **Update `schema.prisma`:**

```prisma
model User {
  id        Int      @id @default(autoincrement())
  email     String   @unique
  password  String
  fullName  String?
  avatar    String?  // New field
  createdAt DateTime @default(now())
}
```

2. **Create migration:**

```powershell
prisma migrate dev --name add_avatar_field
```

---

### **Renaming a Field**

1. **Update schema.prisma:**

```prisma
model User {
  // Changed fullName to name
  name String?  // Previously: fullName
}
```

2. **Create migration:**

```powershell
prisma migrate dev --name rename_fullname_to_name
```

3. **Edit the migration SQL** if needed to preserve data

---

### **Adding a New Model**

1. **Add to `schema.prisma`:**

```prisma
model Post {
  id        Int      @id @default(autoincrement())
  title     String
  content   String?
  authorId  Int
  author    User     @relation(fields: [authorId], references: [id])
  createdAt DateTime @default(now())
}

model User {
  id        Int      @id @default(autoincrement())
  email     String   @unique
  password  String
  fullName  String?
  posts     Post[]   // Relation
  createdAt DateTime @default(now())
}
```

2. **Create migration:**

```powershell
prisma migrate dev --name add_post_model
```

---

## 🚨 Migration Best Practices

### ✅ DO:

1. **Always review** generated migration SQL before applying
2. **Test migrations** on a development database first
3. **Commit migration files** to Git
4. **Use descriptive names** for migrations
5. **Backup production** database before migrating

### ❌ DON'T:

1. **Don't edit** applied migration files
2. **Don't delete** migration files from `prisma/migrations/`
3. **Don't mix** `db push` and `migrate` in the same project
4. **Don't apply** untested migrations to production

---

## 🛠️ Troubleshooting

### **"Database schema is not in sync"**

```powershell
# Development: Reset and start fresh
prisma migrate reset

# Production: Deploy pending migrations
prisma migrate deploy
```

### **"Migration failed"**

```powershell
# Check what went wrong
prisma migrate status

# If in development, reset and try again
prisma migrate reset
```

### **"Prisma Client out of sync"**

```powershell
# Regenerate Prisma Client
prisma generate
```

---

## 📂 Migration File Structure

```
prisma/
├── schema.prisma
└── migrations/
    ├── 20251209160349_init/
    │   └── migration.sql
    ├── 20251210123456_add_avatar/
    │   └── migration.sql
    └── migration_lock.toml
```

---

## 🎯 Next Steps

Now that your database is migrated:

1. ✅ **Restart your FastAPI server** if it's running
2. ✅ **Test your API** with Postman
3. ✅ **Create users** via `/signup` endpoint
4. ✅ Your database is ready for production use!

---

## 📚 Additional Resources

- [Prisma Migrate Docs](https://www.prisma.io/docs/concepts/components/prisma-migrate)
- [Migration Troubleshooting](https://www.prisma.io/docs/guides/database/developing-with-prisma-migrate/troubleshooting-development)
- [Production Migrations](https://www.prisma.io/docs/guides/deployment/deploy-database-changes-with-prisma-migrate)

---

**🎉 Your database is now properly migrated and ready to use!**
