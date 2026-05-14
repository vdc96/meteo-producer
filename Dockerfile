FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY meteo_carmiano.py .

CMD ["python", "meteo_carmiano.py"]