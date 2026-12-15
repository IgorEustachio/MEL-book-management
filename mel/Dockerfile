FROM python:3.12-slim

WORKDIR /app
COPY . .

RUN pip install --no-cache-dir .

CMD ["uvicorn", "--host", "0.0.0.0", "--port", "8000", "mel.app:app"]