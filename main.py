from simple_logger import Logger, LogLevel, JsonFormatter
from prometheus_client import Counter, start_http_server
from threading import Event

logger = Logger(min_level=LogLevel.WARNING, formatter=JsonFormatter())

operations_counter = Counter(
    "demo_operations_total",
    "Total number of demo operations",
)

def main() -> None:
    server, thread = start_http_server(8000, addr="127.0.0.1")
    try:
        perform_operation()
        Event().wait()
    except KeyboardInterrupt:
        print("Stopping metrics server")
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


def perform_operation() -> None:
    logger.warning({"action": "demo_operations_completed"})
    operations_counter.inc()

if __name__ == "__main__":
    main()

