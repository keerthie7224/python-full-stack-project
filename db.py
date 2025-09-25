import os
from supabase import create_client
from dotenv import load_dotenv
# loading environmental variables
load_dotenv()
url=os.getenv("SUPABASE_URL")
key=os.getenv("SUPABASE_KEY")

supabase=create_client(url,key)

def insert_file(file_name, file_path, encrypted_file_path,
                encryption_algorithm, encryption_key, iv, owner_user):
    data = {
        "file_name": file_name,
        "file_path": file_path,
        "encrypted_file_path": encrypted_file_path,
        "encryption_algorithm": encryption_algorithm,
        "encryption_key": encryption_key,
        "iv": iv,
        "owner_user": owner_user
    }
    return supabase.table("files_encryption").insert(data).execute()


# Get file record by ID
def get_file(file_id: int):
    return supabase.table("files_encryption").select("*").eq("file_id", file_id).execute()


# List all files for a user
def list_files(owner_user: str):
    return supabase.table("files_encryption").select("*").eq("owner_user", owner_user).execute()


# Update file metadata
def update_file(file_id: int, updates: dict):
    return supabase.table("files_encryption").update(updates).eq("file_id", file_id).execute()


# Delete file record
def delete_file(file_id: int):
    return supabase.table("files_encryption").delete().eq("file_id", file_id).execute()

# Users table
def create_user(username,email,password_hash):
    data={
        "username":username,
        "email":email,
        "password_hash":password_hash
    }
    return supabase.table("users").insert(data).execute()
def get_user(user_id):
    return supabase.table("users").select("*").eq("user_id",user_id).execute()
def list_users():
    return supabase.table("users").select("*").execute()

#File audit logs table

def log_file_action(file_id,action,performed_by):
    data={
        "file_id":file_id,
        "action":action,
        "performed_by":performed_by
    }
    return supabase.table("file_audit_logs").insert(data).execute()

def get_file_logs(file_id):
    """
    Fetch all logs for a specific file
    """
    return supabase.table("file_audit_logs").select("*").eq("file_id", file_id).execute()


def get_user_logs(user_id):
    """
    Fetch all logs performed by a specific user
    """
    return supabase.table("file_audit_logs").select("*").eq("performed_by", user_id).execute()