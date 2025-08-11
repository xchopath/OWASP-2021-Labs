FROM python:3.11-slim

WORKDIR /app

COPY . .

ENV PYTHONUNBUFFERED=1

RUN pip install flask

EXPOSE 5000

CMD ["python", "app.py"]
