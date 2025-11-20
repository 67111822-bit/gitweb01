# ใช้ Python 3.10 slim-buster เป็น base image
FROM python:3.10-slim-buster

# ตั้งค่า directory ทำงานใน container
WORKDIR /app

# คัดลอกไฟล์ requirements.txt และติดตั้ง packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# คัดลอกโค้ดทั้งหมด (app.py และ templates/) เข้าสู่ container
COPY . .

# กำหนดให้ container expose port 5000
EXPOSE 5000

# คำสั่งที่จะรันเมื่อ container เริ่มทำงาน
CMD ["python", "app.py"]
