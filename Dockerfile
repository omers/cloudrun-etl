FROM python:3.12-slim

# Ensure stdout/stderr logs appear immediately in Cloud Logging without buffering
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Install Python dependencies first to leverage Docker layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the ETL script
COPY etl.py .

# Run as a non-root user for security
RUN useradd --create-home appuser
USER appuser

# Execute the batch script directly (no web server or port exposure needed)
CMD ["python", "etl.py"]
