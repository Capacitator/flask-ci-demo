from app import app, moving_average


def test_moving_average():
    assert moving_average([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5]


def test_health():
    assert app.test_client().get("/health").get_json() == {"status": "ok"}


def test_endpoint_ok():
    r = app.test_client().post("/moving-average", json={"values": [2, 4, 6], "window": 2})
    assert r.get_json() == {"result": [3.0, 5.0]}


def test_endpoint_bad_input():
    assert app.test_client().post("/moving-average", json={}).status_code == 400
