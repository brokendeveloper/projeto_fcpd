FROM python:3.9-slim

WORKDIR /app

COPY app.py .

# Create a directory for the volume mount point
RUN mkdir /data

CMD ["python", "app.py"]
