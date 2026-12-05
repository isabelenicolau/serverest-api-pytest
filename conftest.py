import pytest
import requests
from utils.data_factory import gerar_usuario

BASE_URL = "https://serverest.dev"

@pytest.fixture(scope='session')
def base_url():
    return BASE_URL

@pytest.fixture
def usuario_cadastrado(base_url):
    payload = gerar_usuario()
    res = requests.post(f"{base_url}/usuarios", json=payload)
    assert res.status_code == 201
    user_id = res.json()["_id"]

    yield {"id": user_id, **payload}

    # Teardown: remove o usuário após o teste para manter o ambiente limpo
    requests.delete(f"{base_url}/usuarios/{user_id}")

    