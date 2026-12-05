# Базов Python образ
FROM python:3.11-slim

# Предотвратяване на .pyc файлове и буфериране на логове
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Инсталиране на зависимостите
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копиране на кода на приложението
COPY src/ ./src/

EXPOSE 8000

# Стартиране на FastAPI приложението
CMD ["uvicorn", "src.app:app", "--host", "0.0.0.0", "--port", "8000"]
