FROM python:3.10-slim

WORKDIR /app

COPY backup.py .

RUN pip install mysql-connector-python

CMD ["python", "backup.py"]
