from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from database import collection # Import your collection
from pydantic import BaseModel, EmailStr

app = FastAPI()

# Allow your friend's React app to talk to this Python code
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Change this to your friend's URL later
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define what a "User" looks like
class UserSchema(BaseModel):
    name: str
    email: EmailStr

@app.post("/join")
async def add_user(user: UserSchema):
    # Check if they are already on the list
    existing = await collection.find_one({"email": user.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already on waiting list!")
    
    # Save to MongoDB
    result = await collection.insert_one(user.dict())
    return {"message": "Success!", "id": str(result.inserted_id)}