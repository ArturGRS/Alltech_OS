FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install system dependencies (if any)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file and install python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Expose the port where the agent_os app runs
EXPOSE 8000

# Run the app via Uvicorn so it binds correctly to 0.0.0.0
# Assuming renata_os.py has an 'app' instance of FastAPI/AgentOS
CMD ["uvicorn", "renata_os:app", "--host", "0.0.0.0", "--port", "8000"]
