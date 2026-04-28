import requests
import pytest


@pytest.mark.parametrize("film_id", [4, 1])
def test_verify_film_status_code(film_id):
    url = f"https://swapi.dev/api/films/{film_id}/"
    response = requests.get(url, verify=False)
    print(f"\nStatus code for film {film_id}: {response.status_code}")
    assert response.status_code == 200


@pytest.mark.parametrize("film_id", [4, 1])
def test_verify_film_content(film_id):
    url = f"https://swapi.dev/api/films/{film_id}/"
    response = requests.get(url, verify=False)
    data = response.json()
    if film_id == 4:
        assert data['title'] == "The Phantom Menace"
        assert data['producer'] == "Rick McCallum"
    elif film_id == 1:
        assert data['title'] == "A New Hope"
        assert data['producer'] == "Gary Kurtz, Rick McCallum"


@pytest.mark.parametrize("person_id", [1, 2])
def test_verify_character_name(person_id):
    url = f"https://swapi.dev/api/people/{person_id}/"
    response = requests.get(url, verify=False)
    data = response.json()
    if person_id == 1:
        assert data['name'] == "Luke Skywalker"
    elif person_id == 2:
        assert data['name'] == "C-3PO"


@pytest.mark.parametrize("planet_id", [1, 2])
def test_verify_planet(planet_id):
    url = f"https://swapi.dev/api/planets/{planet_id}/"
    response = requests.get(url, verify=False)
    assert response.status_code == 200
    data = response.json()
    if planet_id == 1:
        assert data['name'] == "Tatooine"
        assert data['climate'] == "arid"
    elif planet_id == 2:
        assert data['name'] == "Alderaan"
        assert data['climate'] == "temperate"
