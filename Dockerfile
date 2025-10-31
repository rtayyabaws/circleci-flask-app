# Use a small official Python image
FROM python:3.11-slim

# Create app dir
WORKDIR /app

# Copy & install deps first (better build cache)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY app ./app

# Expose the port Flask will listen on
EXPOSE 8080

# Run the app
CMD ["python", "app/app.py"]
