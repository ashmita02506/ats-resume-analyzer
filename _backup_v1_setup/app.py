from flask import Flask, render_template, request
import os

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

    saved_files = []

    for file in files:
        if file.filename != '':
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(file_path)
            saved_files.append(file.filename)

    return f"""
        <h2>Job Description Received</h2>
        <p>{jd}</p>
        <h3>Uploaded Resumes:</h3>
        <ul>
            {''.join(f'<li>{f}</li>' for f in saved_files)}
        </ul>
    """

if __name__ == "__main__":
    app.run(debug=True)
