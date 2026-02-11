FROM python:3.13-slim

WORKDIR /app

# Install build dependencies (needed for Cython/GCC)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements_modern.txt .
RUN pip install --no-cache-dir -r requirements_modern.txt

# Copy source code
COPY . .

# Remove any existing Windows build artifacts to ensure clean Linux build
RUN rm -f *.pyd *.so
RUN rm -rf build

# Build extensions
RUN python setup.py build_ext --inplace

# Set entrypoint to bash to allow running commands
CMD ["/bin/bash"]
