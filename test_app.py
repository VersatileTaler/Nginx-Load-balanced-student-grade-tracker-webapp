from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200

def test_instance():
    client = app.test_client()
    response = client.get("/instance")
    assert response.status_code == 200

def test_add_student():
    client = app.test_client()
    response = client.post("/add", data={
        "name":   "John Doe",
        "grades": "85,92,78,90"
    })
    assert response.status_code == 302

def test_delete_student():
    client = app.test_client()
    client.post("/add", data={
        "name":   "Jane Doe",
        "grades": "88,95,72"
    })
    response = client.get("/delete/1")
    assert response.status_code == 302
