# Fashion Wishlist Tracker

## Project Overview

Fashion Wishlist Tracker is a web application built with Flask and SQLAlchemy that allows users to save fashion items they want to purchase in the future.

Users can:

* Add fashion items
* Categorize items
* Set priority levels
* Mark items as purchased
* Track wishlist statistics

The application demonstrates Object-Oriented Programming principles, database integration, API endpoints, error handling, logging, and web development concepts.

---

## Features

### Wishlist Management

* Add wishlist items
* View all items
* Delete items
* Mark items as purchased

### Statistics

* Total number of items
* Total wishlist value
* Purchased items count

### User Interface

* Fashion-themed design
* Responsive layout
* Easy-to-use forms

---

## Technologies Used

### Backend

* Python
* Flask
* SQLAlchemy
* SQLite

### Frontend

* HTML
* CSS
* JavaScript

### Development Tools

* GitHub
* VS Code

---

## Object-Oriented Programming

### Classes

#### WishlistItem

Represents a fashion item stored in the wishlist.

Attributes:

* id
* name
* category
* price
* priority
* purchased

#### WishlistManager

Handles wishlist operations such as adding and deleting items.

### Properties

The project uses a property to format prices:

```python
@property
def formatted_price(self):
    return f"${self.price:.2f}"
```

### Nested Class

```python
class WishlistManager:

    class BudgetTracker:
        ...
```

The nested class is used for budget calculations and statistics.

---

## Database

The project uses SQLite with SQLAlchemy ORM.

Table:

### wishlist_items

Columns:

* id
* name
* category
* price
* priority
* purchased
* created_at

---

## API Endpoints

### Home

```http
GET /
```

Returns the main webpage.

### Get All Items

```http
GET /items
```

### Create Item

```http
POST /items
```

### Delete Item

```http
POST /items/<id>/delete
```

### Mark Item as Purchased

```http
PUT /items/<id>/purchase
```

### Statistics

```http
GET /stats
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
```

### Install Dependencies

```bash
pip install flask flask-sqlalchemy
```

### Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## Project Structure

```text
FashionWishlistTracker/

├── app.py
├── wishlist.db
├── wishlist.log
│
├── templates/
│   └── home.html
│
├── static/
│   └── style.css
│
└── README.md
```

---

## Error Handling

The application validates user input and returns helpful messages for invalid data.

Examples:

* Missing fields
* Invalid prices
* Item not found

---

## Logging

Application events are recorded in:

```text
wishlist.log
```

Examples:

* Item added
* Item deleted
* Item purchased

---

## Future Improvements

* User accounts
* Image uploads
* Search and filtering
* Budget goals
* Outfit recommendations
* Dark mode

---

## Author

Melissa Oliveira

Computer Science Project

Fashion Wishlist Tracker
