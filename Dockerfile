# Base Python image
FROM python:3.11-slim

# Prevent .pyc files and enable unbuffered logging
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY src/ ./src/

EXPOSE 8000

# Run the FastAPI service
CMD ["uvicorn", "src.app:app", "--host", "0.0.0.0", "--port", "8000"]
