# app.py
from datetime import datetime
import logging

from flask import Flask, jsonify, request, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///wishlist.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

logging.basicConfig(
    filename="wishlist.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


class WishlistItem(db.Model):
    __tablename__ = "wishlist_items"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Float, nullable=False)
    priority = db.Column(db.String(20), nullable=False)
    purchased = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    @property
    def formatted_price(self):
        return f"${self.price:.2f}"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "formatted_price": self.formatted_price,
            "priority": self.priority,
            "purchased": self.purchased
        }


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/items", methods=["GET"])
def get_items():
    items = WishlistItem.query.all()
    return jsonify([item.to_dict() for item in items])


@app.route("/items", methods=["POST"])
def create_item():
    data = request.get_json()

    item = WishlistItem(
        name=data["name"],
        category=data["category"],
        price=float(data["price"]),
        priority=data["priority"]
    )

    db.session.add(item)
    db.session.commit()

    return jsonify(item.to_dict())


@app.route("/items/<int:item_id>/purchase", methods=["PUT"])
def purchase_item(item_id):
    item = WishlistItem.query.get(item_id)

    if not item:
        return jsonify({"message": "Item not found"}), 404

    item.purchased = True
    db.session.commit()

    return jsonify(item.to_dict())


@app.route("/stats")
def stats():
    items = WishlistItem.query.all()

    total_value = sum(item.price for item in items)

    return jsonify(
        {
            "total_items": len(items),
            "total_value": total_value
        }
    )


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)