# Lightweight Python runtime ko base image banata hai.
FROM python:3.12-slim

# Container ke andar application working directory set karta hai.
WORKDIR /app

# Dependency file ko separately copy karta hai for better layer caching.
COPY requirements.txt .

# Required Python packages install karta hai.
RUN pip install --no-cache-dir -r requirements.txt

# Application source code image mein copy karta hai.
COPY app/ ./app/

# Application ka intended container port document karta hai.
EXPOSE 5000

# Container start hone par Gunicorn server run karta hai.
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app.main:app"]