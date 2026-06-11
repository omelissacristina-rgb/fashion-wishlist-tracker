import pytest

from app import app, db, WishlistItem


@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"

    with app.app_context():
        db.drop_all()
        db.create_all()

        yield app.test_client()

        db.session.remove()
        db.drop_all()


def test_home_page(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Fashion Wishlist Tracker" in response.data


def test_create_item(client):
    response = client.post(
        "/items",
        json={
            "name": "Pink Dress",
            "category": "Dresses",
            "price": 49.99,
            "priority": "High",
        },
    )

    assert response.status_code == 200
    data = response.get_json()

    assert data["name"] == "Pink Dress"
    assert data["category"] == "Dresses"
    assert data["price"] == 49.99
    assert data["priority"] == "High"
    assert data["purchased"] is False


def test_get_items(client):
    item = WishlistItem(
        name="White Sneakers",
        category="Shoes",
        price=89.99,
        priority="Medium",
    )

    db.session.add(item)
    db.session.commit()

    response = client.get("/items")

    assert response.status_code == 200
    data = response.get_json()

    assert len(data) == 1
    assert data[0]["name"] == "White Sneakers"


def test_mark_item_as_purchased(client):
    item = WishlistItem(
        name="Black Bag",
        category="Bags",
        price=120.00,
        priority="High",
    )

    db.session.add(item)
    db.session.commit()

    response = client.put(f"/items/{item.id}/purchase")

    assert response.status_code == 200
    data = response.get_json()

    assert data["purchased"] is True


def test_stats(client):
    item1 = WishlistItem(
        name="Gold Earrings",
        category="Accessories",
        price=30.00,
        priority="Low",
    )

    item2 = WishlistItem(
        name="Summer Dress",
        category="Dresses",
        price=70.00,
        priority="High",
    )

    db.session.add(item1)
    db.session.add(item2)
    db.session.commit()

    response = client.get("/stats")

    assert response.status_code == 200
    data = response.get_json()

    assert data["total_items"] == 2
    assert data["total_value"] == 100.00