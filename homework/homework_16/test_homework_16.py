import requests

base_url = "https://petstore.swagger.io/v2/pet"


def test_create_pet():
    response = requests.post(base_url, json={"name": "my_pet", "photoUrls": [], "tags": []})

    print(response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["name"] == "my_pet"
    assert "id" in response.json()


def test_get_pet(pet_id):
    response = requests.get(f"{base_url}/{pet_id}")

    print(response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == pet_id


def test_put_pet(pet_id):
    updated = {"id": pet_id, "name": "new_pet", "photoUrls": [], "tags": []}
    response = requests.put(f"{base_url}", json=updated)

    print(response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["name"] == "new_pet"
    assert response.json()["id"] == pet_id


def test_delete_pet(pet_id):
    response = requests.delete(f"{base_url}/{pet_id}")
    print(response.status_code)
    assert response.status_code == 200

    check = requests.get(f"{base_url}/{pet_id}")
    print(check.status_code)
    assert check.status_code == 404
