# Use Python 3.9 slim image
FROM python:3.9-slim

# Set working directory inside the container
WORKDIR /app/

# Copy requirements first (for build cache efficiency)
ADD requirements.txt /app/

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your project files into the container
ADD . /app/

# Expose port 8005 (your chosen external port)
EXPOSE 8005

# Run the FastAPI app using Hypercorn
CMD ["hypercorn", "main:app", "--bind", "0.0.0.0:8000", "--reload"]
