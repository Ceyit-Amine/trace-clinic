FROM python:3.12-slim
WORKDIR /lab
COPY requirements.txt .
RUN pip install --only-binary=:all: --no-cache-dir -r requirements.txt
COPY demo.py test_demo.py ./
ENV PYTHONDONTWRITEBYTECODE=1 HOME=/tmp MLFLOW_ENABLE_TELEMETRY=false
RUN chown 10001 /lab
USER 10001
CMD ["python","demo.py"]
