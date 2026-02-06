import pytest
from utils.api_client import get_request, post_request


@pytest.mark.smoke
def test_get_activities_returns_200(default_headers):
    response = get_request("/api/v1/Activities",default_headers)
    print(response.json())
    assert response.status_code == 200

@pytest.mark.smoke
def test_user_getting_added(default_headers):
    response = post_request("/api/v1/Activities",default_headers)
    print(response.json())
    assert response.status_code == 200
