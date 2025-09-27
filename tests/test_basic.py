import importlib

def test_import_package():
    pkg = importlib.import_module("asyncio_scratch")
    assert hasattr(pkg, "core"), "asyncio_scratch.core should be available"
