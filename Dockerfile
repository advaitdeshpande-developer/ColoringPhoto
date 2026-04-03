FROM python:3.9-slim

WORKDIR /app

# Install system dependencies required by opencv-python
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Download pre-trained models during build
RUN python download_models.py

EXPOSE 5000

CMD ["python", "app.py"]
