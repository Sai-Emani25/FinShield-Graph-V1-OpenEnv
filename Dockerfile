FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install openenv-core and other dependencies
RUN pip install --no-cache-dir \
    pydantic>=2.0.0 \
    networkx>=3.0 \
    fastapi>=0.100.0 \
    uvicorn>=0.22.0 \
    openai>=1.0.0 \
    openenv-core>=0.1.0

# Copy project files
COPY . .

# Expose port 7860 (standard for HF Spaces)
EXPOSE 7860

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Entrypoint: Start the FastAPI OpenEnv server
CMD ["python", "server.py"]
