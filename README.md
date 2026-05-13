# Cipher-Shield

A web-based file encryption tool using a Flask backend and a C-based encryption engine.

## What this project does
This application provides a secure interface to encrypt and decrypt local files. It takes a user-uploaded file and a secret key, then passes them to a high-performance C executable. The C engine processes the file at a binary level to scramble (encrypt) or restore (decrypt) the data, allowing the user to download the processed version instantly.

## Features
- File encryption and decryption via a compiled C executable.
- Local web server for file processing.

## Prerequisites
- Python 3.x
- Flask
- GCC 

## Installation & Usage
1. **Compile the C engine:**
   `gcc main.c -o main.exe`
2. **Run the application:**
   `python app.py`
3. **Access the UI:**
   Open `http://127.0.0.1:5000` in your browser.

## Project Structure
- `app.py`: Flask server logic.
- `main.exe`: Compiled encryption logic.
- `static/`: Background video and assets.
- `templates/`: HTML interface.
