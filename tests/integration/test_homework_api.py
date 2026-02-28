class TestAbsoluteAPI:

    def test_absolute_positive(self, client):
        response = client.post("/api/absolute", json={"number": 5})
        assert response.status_code == 200
        assert response.get_json()["result"] == 5

    def test_absolute_negative(self, client):
        response = client.post("/api/absolute", json={"number": -7})
        assert response.status_code == 200
        assert response.get_json()["result"] == 7

    def test_absolute_invalid_type(self, client):
        response = client.post("/api/absolute", json={"number": "abc"})
        assert response.status_code == 422


class TestFactorialAPI:

    def test_factorial_valid(self, client):
        response = client.post("/api/factorial", json={"number": 5})
        assert response.status_code == 200
        assert response.get_json()["result"] == 120

    def test_factorial_negative(self, client):
        response = client.post("/api/factorial", json={"number": -3})
        assert response.status_code == 422