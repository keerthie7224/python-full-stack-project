
# ---------------- FILES ENCRYPTION ----------------
from db import DatabaseManager  # Make sure db.py is in the same folder

# ---------------- FILES ENCRYPTION ----------------
class FileManager:
    def __init__(self):
        self.db = DatabaseManager()

    def insert_file(self, file_name, file_path, encrypted_file_path,
                    encryption_algorithm, encryption_key, iv, owner_user):
        if not file_name or not file_path or not encrypted_file_path or not owner_user:
            return {"Success": False, "message": "File name, path, encrypted path, and owner are required"}
        result = self.db.insert_file(file_name, file_path, encrypted_file_path,
                                     encryption_algorithm, encryption_key, iv, owner_user)
        if result:
            return {"Success": True, "message": "File inserted successfully"}
        return {"Success": False, "message": "Failed to insert file"}

    def get_file(self, file_id: int):
        result = self.db.get_file(file_id)
        if result:
            return {"Success": True, "data": result}
        return {"Success": False, "message": "File not found"}

    def list_files(self, owner_user: str):
        result = self.db.list_files(owner_user)
        if result:
            return {"Success": True, "data": result}
        return {"Success": False, "message": "No files found for this user"}

    def update_file(self, file_id: int, updates: dict):
        if not updates:
            return {"Success": False, "message": "No updates provided"}
        result = self.db.update_file(file_id, updates)
        if result:
            return {"Success": True, "message": "File updated successfully"}
        return {"Success": False, "message": "Failed to update file"}

    def delete_file(self, file_id: int):
        result = self.db.delete_file(file_id)
        if result:
            return {"Success": True, "message": "File deleted successfully"}
        return {"Success": False, "message": "Failed to delete file"}


# ---------------- USERS ----------------
class UserManager:
    def __init__(self):
        self.db = DatabaseManager()

    def create_user(self, username, email, password_hash):
        if not username or not email or not password_hash:
            return {"Success": False, "message": "Username, email, and password are required"}
        result = self.db.create_user(username, email, password_hash)
        if result:
            return {"Success": True, "message": "User created successfully"}
        return {"Success": False, "message": "Failed to create user"}

    def get_user(self, user_id: int):
        result = self.db.get_user(user_id)
        if result:
            return {"Success": True, "data": result}
        return {"Success": False, "message": "User not found"}

    def list_users(self):
        result = self.db.list_users()
        if result:
            return {"Success": True, "data": result}
        return {"Success": False, "message": "No users found"}


# ---------------- FILE AUDIT LOGS ----------------
class FileAuditManager:
    def __init__(self):
        self.db = DatabaseManager()

    def log_file_action(self, file_id, action, performed_by):
        if not file_id or not action or not performed_by:
            return {"Success": False, "message": "File ID, action, and performed_by are required"}
        result = self.db.log_file_action(file_id, action, performed_by)
        if result:
            return {"Success": True, "message": "File action logged successfully"}
        return {"Success": False, "message": "Failed to log file action"}

    def get_file_logs(self, file_id: int):
        result = self.db.get_file_logs(file_id)
        if result:
            return {"Success": True, "data": result}
        return {"Success": False, "message": "No logs found for this file"}

    def get_user_logs(self, user_id: int):
        result = self.db.get_user_logs(user_id)
        if result:
            return {"Success": True, "data": result}
        return {"Success": False, "message": "No logs found for this user"}
