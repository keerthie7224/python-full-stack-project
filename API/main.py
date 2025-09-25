from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sys, os

# ---------------- Fix import for src folder ----------------
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))
from logic import FileManager, UserManager, FileAuditManager

# ---------------- FastAPI app ----------------
app = FastAPI(title="File Encryption Tool", version="1.0")

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# ---------------- Managers ----------------
file_manager = FileManager()
user_manager = UserManager()
audit_manager = FileAuditManager()

# ---------------- Data Models ----------------
class FileCreate(BaseModel):
    file_name: str
    file_path: str
    encrypted_file_path: str
    encryption_algorithm: str
    encryption_key: str
    iv: str
    owner_user: int

class UserCreate(BaseModel):
    username: str
    email: str
    password_hash: str

# ---------------- API Routes ----------------
@app.get("/")
def home():
    return {"message": "File Encryption Tool API is running"}

# --- User endpoints ---
@app.post("/users/create")
def create_user(user: UserCreate):
    result = user_manager.create_user(user.username, user.email, user.password_hash)
    if not result["Success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    return result

@app.get("/users/{user_id}")
def get_user(user_id: int):
    result = user_manager.get_user(user_id)
    if not result["Success"]:
        raise HTTPException(status_code=404, detail=result["message"])
    return result

# --- File endpoints ---
@app.post("/files/create")
def create_file(file: FileCreate):
    result = file_manager.insert_file(
        file.file_name,
        file.file_path,
        file.encrypted_file_path,
        file.encryption_algorithm,
        file.encryption_key,
        file.iv,
        file.owner_user
    )
    if not result["Success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    return result

@app.get("/files/{file_id}")
def get_file(file_id: int):
    result = file_manager.get_file(file_id)
    if not result["Success"]:
        raise HTTPException(status_code=404, detail=result["message"])
    return result

@app.get("/files/user/{owner_user}")
def list_user_files(owner_user: int):
    result = file_manager.list_files(owner_user)
    if not result["Success"]:
        raise HTTPException(status_code=404, detail=result["message"])
    return result

# --- File Audit Logs endpoints ---
@app.get("/logs/file/{file_id}")
def get_file_logs(file_id: int):
    result = audit_manager.get_file_logs(file_id)
    if not result["Success"]:
        raise HTTPException(status_code=404, detail=result["message"])
    return result

@app.get("/logs/user/{user_id}")
def get_user_logs(user_id: int):
    result = audit_manager.get_user_logs(user_id)
    if not result["Success"]:
        raise HTTPException(status_code=404, detail=result["message"])
    return result

# ---------------- Run server ----------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
