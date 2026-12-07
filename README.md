# Logger Demo

A Python application demonstrating the `simple-logger` package and exposing Prometheus metrics over HTTP.

## Requirements

- Python 3.13 or newer
- uv
- Git

## Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/Nakhtsihal/logger-demo.git
cd logger-demo
uv sync
```

The `simple-logger` package is installed from its GitHub repository.
The selected commit is recorded in `uv.lock`.

## Run

```bash
uv run python main.py
```

On startup, the application:

1. Starts a metrics HTTP server on `127.0.0.1:8000`.
2. Logs a demo operation as a structured JSON message.
3. Increments the operation counter.
4. Waits until you press `Ctrl+C`.

The logger uses `WARNING` as its minimum level, so `DEBUG` and `INFO` messages are filtered out.

## Prometheus metrics

While the application is running, open:

http://127.0.0.1:8000/metrics

Or use:

```bash
curl http://127.0.0.1:8000/metrics
```

The application exposes the following custom counter:

```text
# HELP demo_operations_total Total number of demo operations
# TYPE demo_operations_total counter
demo_operations_total 1.0
```

`demo_operations_total` increases by one each time `perform_operation()` runs.
The application currently performs one operation on startup.

Refreshing `/metrics` does not increase the counter.
The counter starts from zero when the application restarts.

The endpoint also includes default Python runtime metrics provided by `prometheus-client`.

The HTTP server listens only on the local machine. A separate Prometheus server is not required to inspect the endpoint in a browser.

## Stop

Press `Ctrl+C` in the terminal.

The application stops the HTTP server, closes its socket, and waits for the server thread to finish.

## Tests

```bash
uv run python -m pytest
```

The test checks that one call to `perform_operation()` increases the counter by exactly one.

## Update the logger dependency

After changes are pushed to the `simple-logger` repository:

```bash
uv lock --upgrade-package simple-logger
uv sync
```

Commit the updated `uv.lock` to keep the dependency revision reproducible.