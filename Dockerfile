# Use an official Python runtime as a parent image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /app

# Copy and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the current directory contents into the container at /app
COPY . .

# Make port 8000 available to the world outside this container
EXPOSE 8000

# 8. Run Uvicorn bound to 0.0.0.0 so the container can accept outside traffic
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]