FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# System deps (add git + libgomp1 for ML libs)
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# 1) Copy only requirements first (better layer caching)
COPY requirements.txt /app/requirements.txt

# 2) Install python deps
RUN pip install --no-cache-dir -r requirements.txt

# 3) Copy the rest of the app
COPY . /app

EXPOSE 8501

CMD ["streamlit", "run", "app/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
