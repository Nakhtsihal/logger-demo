from prometheus_client import REGISTRY
from main import perform_operation


def test_operations_counter():
    before = REGISTRY.get_sample_value("demo_operations_total")
    perform_operation()
    after = REGISTRY.get_sample_value("demo_operations_total")
    assert after == before + 1