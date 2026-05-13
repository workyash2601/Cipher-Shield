import os
import subprocess
from flask import Flask, render_template, request, send_file

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    choice = request.form.get('choice')
    key = request.form.get('key')
    file = request.files['file']

    
    temp_in = "temp_in.txt"
    temp_out = "temp_out.txt"
    
    file.save(temp_in)

    
    inputs = f"{temp_in}\n{temp_out}\n{key}\n{choice}\n3\n"
    
    try:
       
        p = subprocess.Popen(['main.exe'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        stdout, stderr = p.communicate(input=inputs, timeout=5)
        
        if os.path.exists(temp_out):
            return send_file(temp_out, as_attachment=True)
        else:
            return f"C Output: {stdout} | C Error: {stderr}"
            
    except Exception as e:
        return f"System Error: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True)