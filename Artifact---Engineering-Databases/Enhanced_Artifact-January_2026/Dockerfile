# Include Python slim image
FROM python:3.11-slim

# Create App directory
WORKDIR /app

# Copy Requirements
COPY requirements.txt .

# Install packages from requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code, ignore all from .dockerignore
COPY . .

# Expose port determined by app for connection
EXPOSE 8080

# Run dashboard
CMD ["python", "ProjectTwoDashboard.py"]