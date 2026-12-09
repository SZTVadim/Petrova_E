import pytest
import requests

base_url = "https://petstore.swagger.io/v2/pet"


@pytest.fixture()
def pet_id():
    response = requests.post(base_url, json={"name": "my_pet", "photoUrls": [], "tags": []})
    assert response.status_code == 200
    return response.json()["id"]
