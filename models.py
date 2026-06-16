"""
Arze - SQLAlchemy models.

Seven tables back the whole site:
    users       - accounts (regular + admin, identified by is_admin)
    places      - tourist places
    restaurants - restaurants
    hotels      - hotels
    events      - festivals / seasons
    reviews     - traveler reviews (linked to a user)
    favorites   - many-to-many between users and places

Templates read these models directly through Jinja2 (server-side render),
so to_dict() is no longer used by the views but is kept available in
case you want to log or inspect a row.
"""

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash


db = SQLAlchemy()


# ---------- Users ----------

class User(db.Model, UserMixin):
    __tablename__ = "users"

    id            = db.Column(db.Integer, primary_key=True)
    fullname      = db.Column(db.String(120), nullable=False)
    email         = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    is_admin      = db.Column(db.Boolean, nullable=False, default=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            "id":       self.id,
            "fullname": self.fullname,
            "email":    self.email,
            "is_admin": self.is_admin,
        }


# ---------- Tourist places ----------

class Place(db.Model):
    __tablename__ = "places"

    id          = db.Column(db.String(60),  primary_key=True)
    name        = db.Column(db.String(120), nullable=False)
    region      = db.Column(db.String(120), nullable=False)
    category    = db.Column(db.String(40),  nullable=False)
    image       = db.Column(db.String(500), nullable=False)
    description = db.Column(db.Text,        nullable=False)
    lat         = db.Column(db.Float,       nullable=False)
    lng         = db.Column(db.Float,       nullable=False)

    def to_dict(self):
        return {
            "id":          self.id,
            "name":        self.name,
            "region":      self.region,
            "category":    self.category,
            "image":       self.image,
            "description": self.description,
            "coords":      {"lat": self.lat, "lng": self.lng},
        }


# ---------- Restaurants ----------

class Restaurant(db.Model):
    __tablename__ = "restaurants"

    id          = db.Column(db.String(60),  primary_key=True)
    name        = db.Column(db.String(120), nullable=False)
    city        = db.Column(db.String(120), nullable=False)
    rating      = db.Column(db.Float,       nullable=False, default=4.5)
    cuisine     = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text,        nullable=False)
    phone       = db.Column(db.String(40),  nullable=False)
    image       = db.Column(db.String(500), nullable=False)
    lat         = db.Column(db.Float,       nullable=False)
    lng         = db.Column(db.Float,       nullable=False)

    def to_dict(self):
        return {
            "id":          self.id,
            "name":        self.name,
            "city":        self.city,
            "rating":      self.rating,
            "cuisine":     self.cuisine,
            "description": self.description,
            "phone":       self.phone,
            "image":       self.image,
            "coords":      {"lat": self.lat, "lng": self.lng},
        }


# ---------- Hotels ----------

class Hotel(db.Model):
    __tablename__ = "hotels"

    id          = db.Column(db.String(60),  primary_key=True)
    name        = db.Column(db.String(120), nullable=False)
    city        = db.Column(db.String(120), nullable=False)
    price_range = db.Column(db.String(10),  nullable=False)
    description = db.Column(db.Text,        nullable=False)
    # Amenities are stored as a "|"-separated string to keep the schema simple
    # (no extra table) — to_dict() splits them back into a list for the frontend.
    amenities   = db.Column(db.Text,        nullable=False, default="")
    image       = db.Column(db.String(500), nullable=False)
    email       = db.Column(db.String(200), nullable=False)
    whatsapp    = db.Column(db.String(40),  nullable=False)
    lat         = db.Column(db.Float,       nullable=False)
    lng         = db.Column(db.Float,       nullable=False)

    def to_dict(self):
        return {
            "id":          self.id,
            "name":        self.name,
            "city":        self.city,
            "priceRange":  self.price_range,
            "description": self.description,
            "amenities":   self.amenities.split("|") if self.amenities else [],
            "image":       self.image,
            "email":       self.email,
            "whatsapp":    self.whatsapp,
            "coords":      {"lat": self.lat, "lng": self.lng},
        }


# ---------- Events ----------

class Event(db.Model):
    __tablename__ = "events"

    id          = db.Column(db.String(60),  primary_key=True)
    title       = db.Column(db.String(120), nullable=False)
    when        = db.Column(db.String(80),  nullable=False)
    category    = db.Column(db.String(40),  nullable=False)
    description = db.Column(db.Text,        nullable=False)

    def to_dict(self):
        return {
            "id":          self.id,
            "title":       self.title,
            "when":        self.when,
            "category":    self.category,
            "description": self.description,
        }


# ---------- Reviews ----------

class Review(db.Model):
    __tablename__ = "reviews"

    id      = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    name    = db.Column(db.String(120), nullable=False)
    target  = db.Column(db.String(120), nullable=False)
    rating  = db.Column(db.Integer,     nullable=False)
    comment = db.Column(db.Text,        nullable=False)
    date    = db.Column(db.String(10),  nullable=False)   # YYYY-MM-DD

    def to_dict(self):
        return {
            "id":      self.id,
            "user":    self.name,
            "target":  self.target,
            "rating":  self.rating,
            "comment": self.comment,
            "date":    self.date,
        }


# ---------- Favorites (user ⇄ place) ----------

class Favorite(db.Model):
    __tablename__ = "favorites"

    user_id  = db.Column(db.Integer,    db.ForeignKey("users.id"),  primary_key=True)
    place_id = db.Column(db.String(60), db.ForeignKey("places.id"), primary_key=True)
