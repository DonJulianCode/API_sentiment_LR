
# Sentiment Analysis API (Docker)

## Build
docker build -t sentiment-api .

## Run
docker run -p 8000:8000 sentiment-api

## Docker Compose
docker-compose up --build

## Endpoint
POST /predict
{
  "text": "Este producto es horrible",
  "threshold": 0.65
}
