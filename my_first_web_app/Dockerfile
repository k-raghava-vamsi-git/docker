FROM python:3.11-slim

WORKDIR /app

# 1. Copy only the config file to leverage Docker cache
COPY pyproject.toml .

# 2. Install dependencies (the '.' tells pip to look in the current dir)
# We use --no-root (if supported) or just install the deps
RUN pip install .

# 3. Copy the rest of your code
COPY . .

CMD ["python", "main.py"]