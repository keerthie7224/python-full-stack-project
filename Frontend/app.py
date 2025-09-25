import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"  # FastAPI backend

st.set_page_config(page_title="File Encryption Tool", page_icon="🔐", layout="wide")

st.title("🔐 File Encryption Tool")
st.caption("Frontend connected to FastAPI backend")

# -------------------- SERVER STATUS --------------------
if st.sidebar.button("Check Server Status"):
    try:
        res = requests.get(f"{API_URL}/")
        if res.status_code == 200:
            st.sidebar.success(res.json()["message"])
        else:
            st.sidebar.error("❌ Server error")
    except:
        st.sidebar.error("⚠️ Cannot reach server!")

# -------------------- USER REGISTRATION --------------------
st.header("👤 User Management")

with st.form("register_user"):
    st.subheader("Register New User")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["user", "admin"])
    submitted = st.form_submit_button("Register")

    if submitted:
        data = {"username": username, "password": password, "role": role}
        res = requests.post(f"{API_URL}/users/create", json=data)
        if res.status_code == 200:
            st.success(f"✅ {res.json()['message']}")
        else:
            st.error(f"❌ {res.json()}")

# -------------------- FILE UPLOAD & ENCRYPTION --------------------
st.header("📂 File Encryption")

with st.form("upload_file"):
    user_id = st.text_input("Owner User ID")
    file = st.file_uploader("Choose file")
    algo = st.selectbox("Encryption Algorithm", ["AES", "RSA", "Fernet"])
    key = st.text_input("Encryption Key")
    iv = st.text_input("Initialization Vector (optional)")
    submitted = st.form_submit_button("Encrypt & Upload")

    if submitted:
        if file and user_id:
            data = {
                "file_name": file.name,
                "file_path": f"uploads/{file.name}",
                "encrypted_file_path": f"encrypted/{file.name}.enc",
                "encryption_algorithm": algo,
                "encryption_key": key,
                "iv": iv,
                "owner_user": user_id
            }
            res = requests.post(f"{API_URL}/files/create", json=data)
            if res.status_code == 200:
                st.success(f"✅ {res.json()['message']}")
            else:
                st.error(f"❌ {res.json()}")

# -------------------- LIST FILES --------------------
st.header("📜 My Files")

user_id = st.text_input("Enter User ID to fetch files")
if st.button("List My Files"):
    res = requests.get(f"{API_URL}/files/user/{user_id}")
    if res.status_code == 200:
        st.json(res.json())
    else:
        st.error(f"❌ {res.json()}")

# -------------------- AUDIT LOGS --------------------
st.header("📑 Audit Logs")

if st.button("View All Logs"):
    res = requests.get(f"{API_URL}/audit/logs")
    if res.status_code == 200:
        st.json(res.json())
    else:
        st.error(f"❌ {res.json()}")
