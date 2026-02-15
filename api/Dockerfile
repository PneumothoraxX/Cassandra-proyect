FROM python:3.10-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app

# Librerías del sistema necesarias para cassandra-driver
RUN apt-get update && apt-get install -y \
    build-essential \
    libev-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Ejecuta el servidor en el puerto 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--log-level", "warning", "--no-access-log"]
