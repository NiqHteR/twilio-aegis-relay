FROM python:3.12-slim
WORKDIR /app
COPY . /app
EXPOSE 8080
CMD ["python3", "src/aegis_relay_server.py", "--mode", "serve", "--host", "0.0.0.0", "--port", "8080"]
