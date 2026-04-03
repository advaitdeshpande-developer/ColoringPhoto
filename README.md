# Chroma Cast - AI Image Colorizer

A full-stack, aesthetically pleasing mini web application that uses OpenCV's pre-trained deep learning Models to convert black-and-white images into colorized outputs.

## Project Structure
```text
project/
├── static/
│   ├── output/
│   └── uploads/
├── templates/
│   └── index.html      # The frontend web UI
├── model/              # Directory containing pre-trained models
├── app.py              # Flask server and OpenCV processing
├── requirements.txt    # Python dependencies
└── download_models.py  # Utility to download required Caffe models
```

## Local Setup

### 1. Prerequisites
Ensure you have Python 3.8+ installed on your system. If you do not have it, download it from [Python.org](https://www.python.org/downloads/) or via your package manager.

### 2. Prepare the environment
Clone the repository and spin up a virtual environment:
```bash
python -m venv .venv

# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

### 3. Install packages
```bash
pip install -r requirements.txt
```

### 4. Download Pre-trained Models
The deep learning model requires three files (`colorization_deploy_v2.prototxt`, `colorization_release_v2.caffemodel`, and `pts_in_hull.npy`). You can run the utility script to grab them:
```bash
python download_models.py
```
*(Note: The main `caffemodel` is around 129MB).*

### 5. Run the Server
Start your Flask server:
```bash
python app.py
```
Then navigate to `http://127.0.0.1:5000` in your browser.

---

## Deployment Guide (AWS EC2 & Docker)

### Option 1: Deploy on AWS EC2 (Beginner Friendly)

1. **Launch an EC2 Instance:**
   - Go to AWS Console -> EC2 -> Launch Instance.
   - Choose **Ubuntu 22.04 LTS**.
   - Create a key pair and download it.
   - In security groups, **allow HTTP (port 80)** and SSH (port 22) traffic from anywhere.
   - Launch instance.

2. **Connect to your EC2 Instance:**
   ```bash
   ssh -i your_key.pem ubuntu@your-ec2-public-ip
   ```

3. **Install Dependencies Setup via SSH:**
   ```bash
   sudo apt update
   sudo apt install python3-pip python3-venv libgl1-mesa-glx -y
   
   git clone https://your-repo-link.git colorizer
   cd colorizer
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   
   # Download models
   python download_models.py
   ```
*(Note: `libgl1-mesa-glx` is strictly required on Linux servers to run OpenCV).*

4. **Run via Gunicorn (Production Server):**
   ```bash
   pip install gunicorn
   gunicorn -w 1 -b 0.0.0.0:80 app:app
   ```
   Navigate to your EC2 Public IP address `http://<your-ec2-ip>`!

### Option 2: Deploy using Docker

1. **Create a `Dockerfile`** in your root directory:
```dockerfile
FROM python:3.9-slim

# Install system dependencies required by OpenCV
RUN apt-get update && apt-get install -y libgl1-mesa-glx libglib2.0-0

WORKDIR /app

COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy all project files
COPY . .

# Expose port and run Gunicorn
EXPOSE 5000
CMD ["gunicorn", "-w", "1", "-b", "0.0.0.0:5000", "app:app"]
```

2. **Build and Run Locally:**
```bash
# Ensure models are in your model/ folder first!
docker build -t chroma-cast .
docker run -p 5000:5000 chroma-cast
```
Open `http://localhost:5000`.

---
*Created by [Your Name] for the Mini Project Assignment.*
