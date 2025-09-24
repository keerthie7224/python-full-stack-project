# File Encryption Tool

A File Encryption Tool is a software application designed to protect sensitive files by converting their readable contents into encrypted data that cannot be accessed without the correct decryption key or password. Its primary purpose is to ensure data confidentiality, prevent unauthorized access, secure data during storage and transmission, and comply with data protection regulations. Users can select files for encryption and decryption, manage encryption keys, and control access privileges. The tool uses cryptographic algorithms like AES to securely encrypt file data at the file or even column level (in databases).

# Features

Uses strong encryption algorithms (e.g., AES-256) to secure files.

Allows users to select files or folders for encryption/decryption.

Manages encryption keys securely.

Provides easy encrypt and decrypt options.

Checks file integrity to detect tampering.

Supports batch processing of multiple files.

User-friendly interface (GUI or CLI).

Enables secure sharing of encrypted files.

Offers password protection for access.

Maintains logs for audit and security purposes.

# Project Structure

File Encryption Tool/
|
|---src/          #core application logic
|    |---logic.py #Business logic and task
operations
|    |__db.py     #Database Operations
|
|---api/          #Backend API
|   |__main.py    #FastAPI endpoints
|
|---frontend/     #Frontend Application
|   |__app.py     #streamlit web interface
|
|___requirements.txt #Python Dependencies
|
|___README.md    #Project documentation
|
|___.env #Python Variables 

## Quick Start
### Prerequisites

-Python 3.8 or higher
-A Supabase Account
-Git(Push,Cloning)

### 1.Clone or Download the project

# Option 1:Clone with git
git clone <repository url>

# Option 2:Download and extract the ZIP Files

### 2.Install Dependencies

# Install all required Python Packages
pip install -r requirements.txt

### 3.Set Up Supabase Database

1.Create a Supabase Project:
2.Create the Tasks Table:
  Go to the SQL Editor in your Supabase dashboard
  Run this SQL Command:

  ---sql
  CREATE TABLE files_encryption (
    file_id SERIAL PRIMARY KEY,                 -- Auto-increment ID
    file_name VARCHAR(255) NOT NULL,            -- Original file name
    file_path TEXT NOT NULL,                    -- Path where file is stored
    encrypted_file_path TEXT NOT NULL,          -- Path to encrypted file
    encryption_algorithm VARCHAR(50) NOT NULL,  -- e.g., AES-256, RSA
    encryption_key BYTEA,                       -- Store encrypted key (not raw key)
    iv BYTEA,                                   -- Initialization vector (if applicable)
    owner_user VARCHAR(100),                    -- Who owns the file
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, 
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

**Get Your Credentials:

### 4.Configure Environment Variables

1.Create a `.env` file in the project root
2.Add your Supabase credentials to `.env` 
SUPABASE_URL=your_project_url_here
SUPABASE_KEY=your_anon_key_here

**Example:**
`SUPABASE_URL`="https://wbtaumyixhumontdfzbn.supabase.co"
`SUPABASE_KEY`="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6IndidGF1bXlpeGh1bW9udGRmemJuIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTgwODI0NDIsImV4cCI6MjA3MzY1ODQ0Mn0.pK8_jlzAnoCN5AQ3o0q0_uxOL1ixw-lONLYlRjBpm5o"

### 5.Run the Application

## Streamlit Frontend
stramlit run frontend/app.py

The app will open in your browser at `http://localhost:8501`

# FastAPI Backend

cd api
python main.py

The API will be available at `http://localhost:8000`

# How to use

# Technical  Details

### Technologies used

-**Frontend**: Streamlit (Python web framework)
-**Backend**:FastAPI(Python REST API framework)
-**Database**:Supabase(PostgreSQL-based backend-as-a-service)
**Language**:Python 3.8+

### Key Components

**`src/db.py`**: Database operations

Handles all CRUD operations with Supabase, including storing and managing encrypted file metadata, encryption keys, user information, and audit logs.

**`src/logic.py`**: Business logic

Implements file encryption and decryption processes.

Validates files and user inputs.

Coordinates task processing and interactions with the database layer.
## Troubleshooting

## Common Issues

1. **Module not found" errors**
-Make sure you've installed all dependencies:`pip install -r requirements.txt`
-Check that you've running commands from the correct directory

## Future Enhancements

**Post-Quantum Encryption**: Integrate quantum-resistant algorithms to secure data against future quantum computing threats.

**AI-Powered Threat Detection**: Use AI to identify suspicious activities and anomalies in encryption processes.

**Homomorphic Encryption**: Enable processing of encrypted data without needing to decrypt, preserving privacy.

**Multi-Factor Authentication**: Strengthen user access controls with biometric or two-factor authentication.

**Blockchain Integration**: Use blockchain for immutable audit trails and secure file sharing.

**Automated Key Management**: Implement auto key rotation, backup, and recovery for improved key security.

**Cloud and Edge Support**: Extend encryption capabilities to cloud storages and IoT/edge computing devices.

**Privacy-Preserving Analytics**: Allow encrypted data analysis complying with privacy laws.

**Improved User Interface**: Add user-friendly dashboards, notifications, and multi-language support.

**Compliance and Reporting**: Implement tools to help meet regulatory requirements with detailed audit reports.

### Support
Contact : 8639327507
email: 23b81a7224@cvr.ac.in







