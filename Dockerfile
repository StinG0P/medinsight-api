# 1. Grab a lightweight, blank Linux computer with Python installed
FROM python:3.11-slim

# 2. Create a folder inside that computer to work in
WORKDIR /app

# 3. Copy our shopping list inside, then tell the computer to download everything
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy all our actual project code into the container
COPY . .

# 5. Tell the container how to turn the server on
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]