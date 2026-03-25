# Stage 1: Build stage
FROM python:3.10-slim-bookworm AS builder

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set working directory
WORKDIR /app

# Enable bytecode compilation for faster startup
ENV UV_COMPILE_BYTECODE=1

# Copy only the dependency files first to leverage Docker layer caching
COPY pyproject.toml uv.lock ./

# Install dependencies into a virtual environment
# --frozen ensures we use the exact versions from uv.lock
RUN uv sync --frozen --no-install-project --no-dev

# Copy your application code
COPY . .

# Set the path to use the virtual environment's python and binaries
ENV PATH="/app/.venv/bin:$PATH"

# Run your application (example: FastAPI)
CMD ["uv", "run", "agent.py", "start"]