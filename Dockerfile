FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Expose port 8000 for ADK Web UI
EXPOSE 8000

# Default command to run ADK Web UI
CMD ["adk", "web", ".", "--port", "8000", "--host", "0.0.0.0"]
