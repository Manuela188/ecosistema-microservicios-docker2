FROM python:3.10-slim

WORKDIR /app

COPY app.py .

RUN pip install flask requests mysql-connector-python

CMD ["python", "app.py"]