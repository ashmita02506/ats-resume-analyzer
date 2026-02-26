from flask import Flask, render_template, request
import os 
from utils.resume_parser import extract_text_from_resume

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    jd = request.form['job_description']
    files = request.files.getlist('resumes')

    resume_texts = {}

    for file in files:
        if file.filename != '':
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(file_path)

            extracted_text = extract_text_from_resume(file_path)
            resume_texts[file.filename] = extracted_text[:500]
    print("DEBUG: analyze route reached, resumes =", resume_texts.keys())

    return render_template(
        "results.html",
        job_description=jd,
        resumes=resume_texts
    )
if __name__ == "__main__":
    app.run(debug=True)


