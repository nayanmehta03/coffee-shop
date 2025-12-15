FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app/ .

# Cloud Run expects port 8080
ENV PORT=8080

# Use gunicorn for production
CMD ["gunicorn", "--bind", ":8080", "--workers", "2", "--threads", "8", "app:app"]
