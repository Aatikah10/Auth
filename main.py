
from fastapi import FastAPI, Depends, HTTPException, status, Request
from fastapi.responses import JSONResponse
from typing import List
from prisma import Prisma
import schemas
from auth import hash_pw, verify_pw, create_token, decode_token
from fastapi.security import OAuth2PasswordBearer

db = Prisma()
app = FastAPI()

oauth2 = OAuth2PasswordBearer(tokenUrl="login")

PUBLIC_PATHS = {"/", "/login", "/signup", "/docs", "/openapi.json", "/redoc"}

@app.middleware("http")
async def auth_middleware(request: Request, call_next):
    if request.url.path in PUBLIC_PATHS:
        return await call_next(request)

    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        return JSONResponse(
            status_code=401, 
            content={"detail": "Missing or Invalid Authorization Header"}
        )

    token = auth_header.split(" ")[1]
    
    try:
       
        user_id = decode_token(token)
        
        user = await db.user.find_unique(where={"id": user_id})
        if not user:
            return JSONResponse(
                status_code=401, 
                content={"detail": "User not found"}
            )
        
        # Attach user to request state
        request.state.user = user
        
    except HTTPException as e:
        return JSONResponse(status_code=e.status_code, content={"detail": e.detail})
    except Exception as e:
        return JSONResponse(status_code=401, content={"detail": "Invalid Token"})

    response = await call_next(request)
    return response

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


@app.get("/me", response_model=schemas.UserOut)
async def me(request: Request):
    return request.state.user


async def get_current_user(request: Request):
    """
    Dependency to retrieve the current user from the request state.
    The user is validated and attached by the auth_middleware.
    """
    return request.state.user


@app.get("/dashboard")
async def dashboard(user: schemas.UserOut = Depends(get_current_user)):
    return {
        "message": f"Welcome to the protected dashboard, {user.fullName or 'User'}!",
        "user_id": user.id,
        "email": user.email
    }


@app.post("/posts", response_model=schemas.PostOut, status_code=201)
async def create_post(post: schemas.PostCreate, user: schemas.UserOut = Depends(get_current_user)):
    return await db.post.create(
        data={
            "title": post.title,
            "content": post.content,
            "userId": user.id
        }
    )


@app.get("/posts", response_model=List[schemas.PostOut])
async def get_posts():
    return await db.post.find_many()


@app.get("/my-posts", response_model=List[schemas.PostOut])
async def get_my_posts(user: schemas.UserOut = Depends(get_current_user)):
    return await db.post.find_many(where={"userId": user.id})

