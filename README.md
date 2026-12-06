# SafeAI DevOps Service

## Project overview

SafeAI DevOps is a small HTTP service created for a DevOps take-home assignment. It uses Flask to provide a welcome endpoint and a health endpoint. The project includes pytest tests and Docker configuration for building and running the service with Docker Compose.

The application is configured to listen on `0.0.0.0:5000`. The Docker image starts it with Gunicorn and runs the service as a non-root user.

## Technology stack

- Python 3.12 (Docker base image: `python:3.12-slim`)
- Flask 3.x for the HTTP endpoints
- Gunicorn 22.x or 23.x as the WSGI server in the container
- pytest 8.x for automated tests
- Docker and Docker Compose for container build and operation

Dependencies are listed in `requirements.txt` with major-version bounds.

## Project structure

```text
SafeAI_DevOps/
|-- app.py            # Flask app and HTTP endpoint definitions
|-- test_app.py       # pytest tests for both endpoints
|-- requirements.txt  # Python dependencies (Flask, Gunicorn, pytest)
|-- Dockerfile        # Builds the application image
|-- compose.yaml      # Compose service, published port, restart policy, health check
`-- README.md         # Project documentation
```

Local Python test runs may also create `.venv/`, `.pytest_cache/`, `__pycache__/`, or dependency-install folders. These are local environment artifacts, not application source files.

## API endpoints

Both endpoints use the HTTP `GET` method and return JSON.

### `GET /`

Returns a welcome message.

Example response:

```json
{
  "message": "Welcome to the Flask service!"
}
```

### `GET /health`

Returns the service health status. The Compose health check calls this endpoint.

Example response:

```json
{
  "status": "healthy"
}
```

## Prerequisites

- Docker Desktop (or another Docker Engine installation) with Docker Compose available.
- Python 3.12 or a compatible Python version and `pip` if you want to run the tests directly on your machine instead of inside Docker.

## Run with Docker Compose

Run these commands from the project root, where `compose.yaml` is located.

1. Build the image and start the service in the background:

   ```sh
   docker compose up --build -d
   ```

   Compose uses the current directory as the build context and the existing `Dockerfile`. It publishes container port `5000` on host port `5000`.

2. Check the service state:

   ```sh
   docker compose ps
   ```

   Compose reports the container state and, after health checks begin, its health status.

## Verify the application

With the Compose service running, request the health endpoint:

```sh
curl http://localhost:5000/health
```

Expected body:

```json
{"status":"healthy"}
```

You can also check the welcome endpoint:

```sh
curl http://localhost:5000/
```

Expected body:

```json
{"message":"Welcome to the Flask service!"}
```

On Windows PowerShell, `Invoke-RestMethod http://localhost:5000/health` and `Invoke-RestMethod http://localhost:5000/` can be used in place of `curl`.

## Run tests locally

From the project root, create and activate a virtual environment, install the listed dependencies, and run pytest.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
```

### macOS or Linux

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

The tests use Flask's test client, so they do not require starting the server or Docker container.

## Logs and stopping the service

Follow the service logs:

```sh
docker compose logs -f safeai-service
```

Stop and remove the Compose container and its default network:

```sh
docker compose down
```

The built image remains available locally after `docker compose down`.

## Health check and restart policy

The Compose health check runs Python's standard-library `urllib.request` against `http://127.0.0.1:5000/health` from inside the container. It does not rely on `curl` or `wget`. A successful HTTP response passes the check; a connection error or unsuccessful HTTP status causes it to fail.

- `interval: 30s` runs the check every 30 seconds.
- `timeout: 3s` limits how long each check can take.
- `retries: 3` marks the container unhealthy after three consecutive failed checks.
- `start_period: 10s` allows the application time to start before failures count toward the retry limit.

The `unless-stopped` restart policy asks Docker to restart the container if its process exits, and to keep it running after daemon restarts unless it was explicitly stopped. A health check reports health; it does not itself restart an unhealthy container.

## Verification status

- The two pytest endpoint tests were run and passed (`2 passed`).
- `docker compose config --quiet` was run successfully to validate the Compose configuration.
- The `safeai-service:latest` image was built successfully from the Dockerfile.
- Starting the service with Compose and making HTTP requests to the running container have not yet been verified in this project session. Use the commands above to perform those checks.

## Possible future improvements

- Add a `.dockerignore` file to exclude local environments, caches, and test artifacts from the Docker build context.
- Separate runtime dependencies from test-only dependencies so pytest is not installed in the production image.
- Add endpoint behavior for real readiness checks if the service later depends on external services.
- Add structured logging, configuration through environment variables, and automated image scanning as operational needs grow.
