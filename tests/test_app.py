from app.app import app

def test_root_returns_200():
    with app.test_client() as c:
        r = c.get("/")
        assert r.status_code == 200
        assert "message" in r.get_json()
