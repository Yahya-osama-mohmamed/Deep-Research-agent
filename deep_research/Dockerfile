# syntax=docker/dockerfile:1
FROM python:3.11-slim

WORKDIR /app

# Install uv (modern Python package manager)
RUN pip install --no-cache-dir uv

# Copy source code and requirements
COPY . .

# Install dependencies with uv
RUN uv pip install --system -r requirements.txt

# Expose Gradio's default port
EXPOSE 7860

# Entrypoint
CMD ["python", "deep_research.py"]
