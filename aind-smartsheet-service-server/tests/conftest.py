"""Set up fixtures to be used across all test modules."""

import json
import os
from pathlib import Path
from typing import Any, Generator
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from fastapi_cache import FastAPICache
from fastapi_cache.backends.inmemory import InMemoryBackend
from pydantic import RedisDsn

from aind_smartsheet_service_server.configs import settings
from aind_smartsheet_service_server.models import SheetFields

RESOURCES_DIR = Path(os.path.dirname(os.path.realpath(__file__))) / "resources"

patch(
    "fastapi_cache.decorator.cache", lambda *args, **kwargs: lambda f: f
).start()


@pytest.fixture(autouse=True)
def empty_memory_caches() -> None:
    """Start each test with empty in-memory caches, since the tests share
    the app and its state."""
    from aind_smartsheet_service_server.main import app
    from aind_smartsheet_service_server.sheet_cache import MemoryCache

    if hasattr(app.state, "sheet_memory"):
        app.state.sheet_memory = MemoryCache()
        app.state.sheet_index_cache.memory = MemoryCache()


@pytest.fixture()
def in_memory_cache() -> InMemoryBackend:
    """Fresh in-memory cache. FastAPICache.init only takes effect once, so
    reset it first in case another test initialized a different backend."""
    FastAPICache.reset()
    backend = InMemoryBackend()
    backend._store.clear()
    FastAPICache.init(backend, prefix="test")
    return backend


@pytest.fixture()
def mock_raw_funding_sheet() -> SheetFields:
    """Raw funding sheet."""
    with open(RESOURCES_DIR / "funding.json") as f:
        contents = json.load(f)
    return SheetFields.model_validate(contents)


@pytest.fixture()
def mock_raw_protocols_sheet() -> SheetFields:
    """Expected raw protocols sheet."""
    with open(RESOURCES_DIR / "protocols.json") as f:
        contents = json.load(f)
    return SheetFields.model_validate(contents)


@pytest.fixture()
def mock_raw_perfusions_sheet() -> SheetFields:
    """Expected raw protocols sheet."""
    with open(RESOURCES_DIR / "perfusions.json") as f:
        contents = json.load(f)
    return SheetFields.model_validate(contents)


@pytest.fixture()
def mock_raw_mouse_tracking_sheet() -> SheetFields:
    """Raw mouse tracking sheet."""
    with open(RESOURCES_DIR / "mouse_tracker_example.json") as f:
        contents = json.load(f)
    return SheetFields.model_validate(contents)


@pytest.fixture()
def mock_raw_imaging_queue_sheet() -> SheetFields:
    """Expected raw imaging queue sheet."""
    with open(RESOURCES_DIR / "imq_sheet_example.json") as f:
        contents = json.load(f)
    return SheetFields.model_validate(contents)


@pytest.fixture()
def mock_raw_qc_sheet() -> SheetFields:
    """Expected raw qc sheet."""
    with open(RESOURCES_DIR / "qc_sheet_example.json") as f:
        contents = json.load(f)
    return SheetFields.model_validate(contents)


@pytest.fixture()
def mock_raw_sample_tracking_sheet() -> SheetFields:
    """Expected raw status tracking sheet."""
    with open(RESOURCES_DIR / "st_sheet_example.json") as f:
        contents = json.load(f)
    return SheetFields.model_validate(contents)


@pytest.fixture(scope="session")
def client() -> Generator[TestClient, Any, None]:
    """Creating a client for testing purposes."""

    # Import moved to be able to mock cache
    from aind_smartsheet_service_server.main import app

    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="function")
def client_with_redis() -> Generator[TestClient, Any, None]:
    """Creating a client when settings have a redis_url. Only used in one test
    to verify the lifespan method in main is called correctly."""

    # Import moved to be able to mock cache
    from aind_smartsheet_service_server.main import app

    settings_with_redis = settings.model_copy(
        update={"redis_url": RedisDsn("redis://example.com:1234")}, deep=True
    )
    with (
        patch(
            "aind_smartsheet_service_server.main.settings",
            settings_with_redis,
        ),
        patch(
            "aind_smartsheet_service_server.main.from_url", return_value=None
        ),
        patch(
            "aind_smartsheet_service_server.main.RedisBackend",
            return_value=None,
        ),
        patch(
            "aind_smartsheet_service_server.main.Semaphore",
            return_value=None,
        ),
    ):
        with TestClient(app) as c:
            yield c
