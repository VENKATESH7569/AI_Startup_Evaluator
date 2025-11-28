FROM python:3.10-slim

# Set working directory in the container
WORKDIR /app

# Copy requirements first (better caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire project
COPY . .

# Expose the port Flask uses
EXPOSE 5000

# Run your app
CMD ["python", "app.py"]
