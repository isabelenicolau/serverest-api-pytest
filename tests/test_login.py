import requests

def test_login_com_sucesso(base_url, usuario_cadastrado):
    payload = {
        "email": usuario_cadastrado["email"],
        "password": usuario_cadastrado["password"]
    }
    response = requests.post(f"{base_url}/login", json=payload)
    body = response.json()

    assert response.status_code == 200
    assert body["message"] == "Login realizado com sucesso"
    assert "authorization" in body
    assert body["authorization"].startswith("Bearer ")

def test_login_com_senha_invalida(base_url, usuario_cadastrado):
    payload = {
        "email": usuario_cadastrado["email"],
        "password": "senha_incorreta_123"
    }
    response = requests.post(f"{base_url}/login", json=payload)
    body = response.json()

    assert response.status_code == 401
    assert body["message"] == "Email e/ou senha inválidos"
    assert "authorization" not in body

