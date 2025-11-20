from flask import Flask, render_template

app = Flask(__name__)

# หน้า 1: หน้าหลัก ("/")
@app.route('/')
def home():
    data = {
        'student_id': '67111822',  # <<-- เปลี่ยนเป็นรหัสนักศึกษาของคุณ
        'name': 'Chakkaphan Thongthes',      # <<-- เปลี่ยนเป็นชื่อของคุณ
        'github_link': 'https://github.com/chaipor/CE341.git', # <<-- เปลี่ยนเป็นลิงก์ GitHub ของคุณ
        'dockerhub_link': 'https://hub.docker.com/r/YOUR_USERNAME/YOUR_IMAGE' # <<-- เปลี่ยนเป็นลิงก์ Docker Hub ของคุณ
    }
    return render_template('home.html', **data)

# หน้า 2: หน้า Git ("/git")
@app.route('/git')
def git_page():
    return render_template('git.html')

# หน้า 3: หน้า Docker ("/docker")
@app.route('/docker')
def docker_page():
    return render_template('docker.html')

if __name__ == '__main__':
    # รันแอปพลิเคชันบนพอร์ต 5000 (พอร์ตมาตรฐานใน Docker)
    app.run(debug=True, host='0.0.0.0', port=5000)
