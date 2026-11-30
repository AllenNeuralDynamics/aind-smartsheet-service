"""Module to test main app"""

from unittest.mock import AsyncMock, patch

import pytest
from fastapi.testclient import TestClient
from redis.asyncio.retry import Retry
from redis.exceptions import ConnectionError, TimeoutError

from aind_smartsheet_service_server.configs import settings
from aind_smartsheet_service_server.exaspim_models import EXASPIM_SHEETS
from aind_smartsheet_service_server.sheet_cache import MemoryCache


class TestMain:
    """Tests app endpoints"""

    def test_app_with_redis(self, client_with_redis: TestClient):
        """Tests client is instantiated correctly when redis_url set."""
        from aind_smartsheet_service_server import main

        response = client_with_redis.get("/healthcheck")
        assert 200 == response.status_code
        kwargs = main.from_url.call_args.kwargs
        assert kwargs["socket_timeout"] == 5
        assert kwargs["socket_connect_timeout"] == 5
        assert kwargs["health_check_interval"] == 30
        assert isinstance(kwargs["retry"], Retry)
        assert kwargs["retry_on_error"] == [ConnectionError, TimeoutError]

    def test_app_with_in_memory_cache(self, client: TestClient):
        """Tests client is instantiated correctly when redis_url None."""
        response = client.get("/healthcheck")
        assert 200 == response.status_code
        assert isinstance(client.app.state.sheet_memory, MemoryCache)

    @patch(
        "aind_smartsheet_service_server.sheet_cache.SheetIndexCache"
        ".refresh_periodically",
        new_callable=AsyncMock,
    )
    def test_app_starts_cache_refresh(self, mock_refresh: AsyncMock):
        """Tests the exaSPIM sheets are refreshed in the background when
        cache_refresh_interval is set."""
        from aind_smartsheet_service_server.main import app

        with patch.object(settings, "cache_refresh_interval", 300):
            with TestClient(app) as c:
                response = c.get("/healthcheck")
        assert 200 == response.status_code
        mock_refresh.assert_awaited_once_with(
            sheets=[(s_id, c_id) for s_id, _, c_id in EXASPIM_SHEETS],
            interval=300,
        )


if __name__ == "__main__":
    pytest.main([__file__])
