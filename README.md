# SafeAI DevOps Service

## Overview

This project is a small Flask HTTP service for a DevOps take-home assignment. It provides a welcome endpoint and a health endpoint. Docker Compose builds and runs the service with Gunicorn as a non-root user.

## Technology stack

- Python 3.12 and Flask
- Gunicorn as the container's WSGI server
- pytest for endpoint tests
- Docker and Docker Compose

## Project files

```text
SafeAI_DevOps/
|-- app.py            # Flask application and routes
|-- test_app.py       # Tests for both routes
|-- requirements.txt  # Flask, Gunicorn, and pytest dependencies
|-- Dockerfile        # Container image instructions
|-- compose.yaml      # Compose service, port, health check, restart policy
`-- README.md         # Project documentation
```

## API endpoints

Both endpoints accept `GET` requests and return JSON.

### `GET /`

Returns:

```json
{"message":"Welcome to the Flask service!"}
```

### `GET /health`

Returns:

```json
{"status":"healthy"}
```

## Prerequisites

- Docker Desktop or another Docker Engine installation with Docker Compose.
- A terminal opened in the project root (the directory containing `compose.yaml`).

## Build and start with Docker Compose

From the project root, run:

```powershell
docker compose up --build -d
```

This builds the image from the existing `Dockerfile` and starts the `safeai-service` container in the background. Host port `5000` is mapped to container port `5000`.

Check the service state with:

```powershell
docker compose ps
```

## Verify the running application

The service was started with Docker Compose, and both `GET /` and `GET /health` were verified. The expected JSON responses are shown in the endpoint section above. The health endpoint should report `healthy` after the container starts.

## Run the tests

The tests were successfully run inside a temporary Docker container. The project directory was mounted read-only at `/tests`, making `test_app.py` available without adding test files to the application image. This is the PowerShell command used and verified from the project root:

```powershell
docker compose run --rm --no-deps `
  -v "${PWD}:/tests:ro" `
  --entrypoint python safeai-service `
  -m pytest -v -p no:cacheprovider /tests/test_app.py
```

Both endpoint tests passed. `--rm` removes the temporary test container when it exits; `--no-deps` avoids starting dependent services; the read-only mount lets pytest read the project files without changing them; and `-p no:cacheprovider` avoids writing a pytest cache inside the container.

The local Python virtual-environment instructions are omitted because they were not verified on Windows, macOS, or Linux in this project session.

## Logs and stopping the service

Follow the service logs:

```powershell
docker compose logs -f safeai-service
```

Stop and remove the Compose container and its default network:

```powershell
docker compose down
```

The built image remains available locally after `docker compose down`.

## Health check and restart behavior

Compose checks `GET /health` from inside the container using Python's standard-library `urllib.request`; it does not depend on `curl` or `wget`. The check runs every 30 seconds, has a 3-second timeout, allows 3 consecutive failures, and has a 10-second startup grace period. An unhealthy status alone does not restart the container.

The service uses the `unless-stopped` restart policy. Restart behavior was tested by sending `SIGTERM` to Gunicorn (the container's main process). Docker restarted the container; the inspected restart count changed to `1` and its start time advanced.

## Verification summary

- Docker image built and service started with Docker Compose.
- Both API endpoints were verified.
- Both pytest endpoint tests passed in the temporary Docker container described above.
- The container restart behavior was tested and confirmed.
- Local Python setup commands were not tested on Windows, macOS, or Linux.

## Possible future improvements

- Add a `.dockerignore` file to keep local caches and virtual environments out of Docker build contexts.
- Separate test-only dependencies from runtime dependencies.
- Add structured logging or environment-based configuration if the service grows.
