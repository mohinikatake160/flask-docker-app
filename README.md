# Flask Docker App

A small Flask app with a visit counter, packaged with Docker.

## Run it

docker run -d -p 5000:5000 -v visits-data:/data mohinikatke160/flask-docker-app:1.0

Open http://localhost:5000

## Build it yourself

docker build -t flask-docker-app:1.0 .
docker run -d -p 5000:5000 -v visits-data:/data flask-docker-app:1.0


## What I learned
- Images vs containers
- Port mapping with -p
- Persisting data with volumes
- Pushing images to Docker Hub