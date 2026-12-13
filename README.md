# Flask CI demo (Week 1 practice)
Tiny Flask API with tests, a Dockerfile and a GitHub Actions pipeline (test, then build and smoke-test the image).

    docker build -t flask-ci-demo .
    docker run -p 5000:5000 flask-ci-demo
    curl localhost:5000/health
    curl -X POST localhost:5000/moving-average -H 'Content-Type: application/json' -d '{"values":[1,2,3,4],"window":2}'
