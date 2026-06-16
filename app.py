"""
Arze - Flask backend (server-rendered, no JSON API).

Routes render Jinja2 templates and forms POST traditionally.
Authentication uses Flask-Login. Admin pages require is_admin=True
on the User row.

Default admin (created on first run by seed.py):
    email:    admin@arze.example
    password: admin1234

Run:
    pip install flask flask-sqlalchemy flask-login
    python app.py
Then open http://127.0.0.1:5000/
"""

import os
import re
from datetime import date
from functools import wraps

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, abort
)
from flask_login import (
    LoginManager, login_user, logout_user,
    login_required, current_user
)

from models import db, User, Place, Restaurant, Hotel, Event, Review, Favorite
from seed import seed


# ---------- App setup ----------

# Put the SQLite database in a clearly-named "database/" folder next to this file
# instead of Flask's default "instance/" folder.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_DIR   = os.path.join(BASE_DIR, "database")
os.makedirs(DB_DIR, exist_ok=True)

app = Flask(__name__)
app.config["SECRET_KEY"] = "arze-dev-secret-change-in-production"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(DB_DIR, "arze.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# Mapping of admin url segment -> model class
MODELS = {
    "places":      Place,
    "restaurants": Restaurant,
    "hotels":      Hotel,
    "events":      Event,
}

PLACE_CATEGORIES = [
    {"id": "all",       "label": "All"},
    {"id": "nature",    "label": "Nature"},
    {"id": "history",   "label": "History"},
    {"id": "city",      "label": "Cities"},
    {"id": "religious", "label": "Religious"},
    {"id": "beaches",   "label": "Beaches"},
]


# ---------- Helpers ----------

def admin_required(view):
    """Block a page for non-admins (redirects, not 403)."""
    @wraps(view)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated:
            flash("Please sign in to continue.", "error")
            return redirect(url_for("login"))
        if not current_user.is_admin:
            flash("Administrator access required.", "error")
            return redirect(url_for("index"))
        return view(*args, **kwargs)
    return wrapper


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")


def make_unique_id(model, base):
    base = slugify(base) or "item"
    candidate = base
    n = 1
    while model.query.get(candidate):
        n += 1
        candidate = f"{base}-{n}"
    return candidate


def is_valid_email(value):
    return bool(re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", value or ""))


# ---------- Template helpers (available in every template) ----------

@app.context_processor
def inject_globals():
    """Make some common values available in all templates."""
    fav_ids = []
    if current_user.is_authenticated:
        fav_ids = [f.place_id for f in
                   Favorite.query.filter_by(user_id=current_user.id).all()]
    return {
        "current_user": current_user,
        "fav_ids": fav_ids,
        "current_year": date.today().year,
    }


# ---------- Static page data (dishes + culture rows) ----------

DISHES = [
    {"name": "Hummus",    "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/bf/Lebanese_style_hummus.jpg/960px-Lebanese_style_hummus.jpg",
     "description": "Silky puree of chickpeas, tahini, lemon, and garlic - best scooped with warm pita and a drizzle of olive oil."},
    {"name": "Kibbeh",    "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/88/Kibbeh3.jpg/960px-Kibbeh3.jpg",
     "description": "Lebanon's beloved national dish - fine bulgur shells stuffed with spiced minced meat, pine nuts, and onions."},
    {"name": "Manakish",  "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/09/Zaatar_Mankousheh.jpg/960px-Zaatar_Mankousheh.jpg",
     "description": "Stone-baked flatbread topped with zaatar and olive oil - the breakfast everyone in Lebanon grew up on."},
    {"name": "Tabbouleh", "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ac/Tabouleh_1.JPG/960px-Tabouleh_1.JPG",
     "description": "A vibrant, herb-forward salad of parsley, mint, tomato, bulgur, lemon, and olive oil - fresh in every bite."},
    {"name": "Fattoush",  "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/93/Fattoush_mixed-salad.jpg/960px-Fattoush_mixed-salad.jpg",
     "description": "Crisp garden salad with sumac, pomegranate molasses, and toasted pita chips for the perfect crunch."},
    {"name": "Shawarma",  "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e3/%D0%A8%D0%B0%D1%83%D1%80%D0%BC%D0%B0_6.jpg/960px-%D0%A8%D0%B0%D1%83%D1%80%D0%BC%D0%B0_6.jpg",
     "description": "Spit-roasted marinated meat, sliced thin and wrapped with garlic toum, pickles, and fries - a street-food classic."},
]

CULTURE_ROWS = [
    {"title": "Traditions",
     "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f1/Lunch_met_het_gerecht_Meze%2C_Bestanddeelnr_255-6517.jpg/960px-Lunch_met_het_gerecht_Meze%2C_Bestanddeelnr_255-6517.jpg",
     "body": "Family is the backbone of Lebanese life. Long Sunday lunches, weddings that fill entire villages, and the ritual of welcoming guests with coffee and sweets are everyday traditions you'll feel everywhere you go."},
    {"title": "Music & Dabke",
     "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b3/Palestinian_girls_dancing_traditional_Dabke.jpg/1280px-Palestinian_girls_dancing_traditional_Dabke.jpg",
     "body": "From Fairuz at sunrise to the foot-stomping circle dance of Dabke at weddings, music is the country's heartbeat. Listen for the oud, the qanun, and the drum line that turns any gathering into a celebration."},
    {"title": "Art & Architecture",
     "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/fc/Anjar_vu_du_palais.jpg/1280px-Anjar_vu_du_palais.jpg",
     "body": "Phoenician ports, Roman temples, Mamluk mosques, Crusader castles, Ottoman palaces, and French-era stone arcades - Lebanon's cities are a living layered museum of Mediterranean civilizations."},
    {"title": "Religion & Diversity",
     "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d5/Mohammad_Al-Amin_Mosque_during_2019_Lebanese_revolution.jpg/1280px-Mohammad_Al-Amin_Mosque_during_2019_Lebanese_revolution.jpg",
     "body": "Eighteen officially recognized religious communities live side by side. Church bells and the call to prayer often share the same skyline - a defining and remarkable feature of Lebanese identity."},
    {"title": "Lifestyle & Hospitality",
     "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Petra_metzes.jpg/960px-Petra_metzes.jpg",
     "body": "Lebanese hospitality is famous for a reason. Expect to be offered food the moment you walk in, refused payment by a new friend, and invited home after the briefest conversation. Say yes - that's where the magic happens."},
]


# ---------- Public pages ----------

@app.route("/")
def index():
    featured = Place.query.limit(3).all()
    return render_template("index.html", featured=featured)


@app.route("/places")
def places():
    category = request.args.get("category", "all")
    if category == "all":
        items = Place.query.all()
    else:
        items = Place.query.filter_by(category=category).all()
    return render_template(
        "places.html",
        items=items,
        categories=PLACE_CATEGORIES,
        active_category=category,
    )


@app.route("/food")
def food():
    items = Restaurant.query.all()
    return render_template("food.html", dishes=DISHES, restaurants=items)


@app.route("/hotels")
def hotels():
    items = Hotel.query.all()
    return render_template("hotels.html", hotels=items)


@app.route("/culture")
def culture():
    return render_template("culture.html", rows=CULTURE_ROWS)


@app.route("/events")
def events():
    items = Event.query.all()
    return render_template("events.html", events=items)


@app.route("/map")
def map_page():
    return render_template(
        "map.html",
        places=Place.query.all(),
        hotels=Hotel.query.all(),
        restaurants=Restaurant.query.all(),
    )


@app.route("/details/<string:type_>/<string:item_id>")
def details(type_, item_id):
    model = MODELS.get(type_ + "s") if type_ in ("place", "restaurant", "hotel") else None
    if not model:
        abort(404)
    item = model.query.get(item_id)
    if not item:
        abort(404)
    return render_template("details.html", item=item, type_=type_)


# ---------- Reviews ----------

@app.route("/reviews", methods=["GET", "POST"])
def reviews():
    if request.method == "POST":
        if not current_user.is_authenticated:
            flash("Please sign in to leave a review.", "error")
            return redirect(url_for("login"))

        target = (request.form.get("target") or "").strip()
        comment = (request.form.get("comment") or "").strip()
        try:
            rating = int(request.form.get("rating") or 0)
        except ValueError:
            rating = 0

        if not target:
            flash("Please pick a place or restaurant.", "error")
        elif rating < 1 or rating > 5:
            flash("Please pick a rating between 1 and 5.", "error")
        elif len(comment) < 10:
            flash("Comment must be at least 10 characters.", "error")
        else:
            review = Review(
                user_id=current_user.id,
                name=current_user.fullname,
                target=target,
                rating=rating,
                comment=comment,
                date=date.today().isoformat(),
            )
            db.session.add(review)
            db.session.commit()
            flash("Thanks! Your review has been posted.", "success")
            return redirect(url_for("reviews"))

    all_reviews = Review.query.order_by(Review.id.desc()).all()
    targets = (
        [("Places", [p.name for p in Place.query.all()])]
        + [("Restaurants", [r.name for r in Restaurant.query.all()])]
    )
    return render_template(
        "reviews.html",
        reviews=all_reviews,
        target_groups=targets,
    )


# ---------- Favorites ----------

@app.post("/favorite/<string:place_id>")
@login_required
def toggle_favorite(place_id):
    if not Place.query.get(place_id):
        abort(404)

    existing = Favorite.query.filter_by(
        user_id=current_user.id, place_id=place_id
    ).first()
    if existing:
        db.session.delete(existing)
        flash(f"Removed from favorites.", "success")
    else:
        db.session.add(Favorite(user_id=current_user.id, place_id=place_id))
        flash(f"Added to favorites.", "success")
    db.session.commit()

    # Return to the page the click came from (Referer), or /places.
    return redirect(request.referrer or url_for("places"))


@app.route("/favorites")
@login_required
def favorites_page():
    favs = Favorite.query.filter_by(user_id=current_user.id).all()
    place_ids = [f.place_id for f in favs]
    items = Place.query.filter(Place.id.in_(place_ids)).all() if place_ids else []
    return render_template("favorites.html", items=items)


# ---------- Auth ----------

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""

        if not is_valid_email(email):
            flash("Please enter a valid email address.", "error")
        elif len(password) < 1:
            flash("Please enter your password.", "error")
        else:
            user = User.query.filter_by(email=email).first()
            if user and user.check_password(password):
                login_user(user)
                # Admin? Send to dashboard. Regular user? Send home.
                if user.is_admin:
                    flash("Signed in as administrator.", "success")
                    return redirect(url_for("admin_dashboard"))
                flash(f"Welcome back, {user.fullname.split(' ')[0]}.", "success")
                return redirect(url_for("index"))
            flash("Invalid email or password.", "error")

    return render_template("login.html")


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        fullname = (request.form.get("fullname") or "").strip()
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""
        confirm = request.form.get("confirm") or ""
        terms = request.form.get("terms")

        if len(fullname) < 3:
            flash("Please enter your full name.", "error")
        elif not is_valid_email(email):
            flash("Please enter a valid email address.", "error")
        elif len(password) < 6:
            flash("Password must be at least 6 characters.", "error")
        elif password != confirm:
            flash("Passwords do not match.", "error")
        elif not terms:
            flash("You must accept the terms.", "error")
        elif User.query.filter_by(email=email).first():
            flash("An account with this email already exists.", "error")
        else:
            user = User(fullname=fullname, email=email, is_admin=False)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            login_user(user)
            flash("Account created. Welcome to Arze!", "success")
            return redirect(url_for("index"))

    return render_template("signup.html")


@app.post("/logout")
def logout():
    logout_user()
    flash("Signed out.", "success")
    return redirect(url_for("index"))


# ---------- Account update ----------

@app.route("/account", methods=["GET", "POST"])
@login_required
def account():
    if request.method == "POST":
        fullname = (request.form.get("fullname") or "").strip()
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""
        confirm = request.form.get("confirm") or ""

        if len(fullname) < 3:
            flash("Please enter your full name.", "error")
        elif not is_valid_email(email):
            flash("Please enter a valid email address.", "error")
        elif password and len(password) < 6:
            flash("New password must be at least 6 characters.", "error")
        elif password and password != confirm:
            flash("Passwords do not match.", "error")
        else:
            # Make sure the new email isn't taken by someone else
            other = User.query.filter_by(email=email).first()
            if other and other.id != current_user.id:
                flash("That email is already in use.", "error")
            else:
                current_user.fullname = fullname
                current_user.email = email
                if password:
                    current_user.set_password(password)
                db.session.commit()
                flash("Your account has been updated.", "success")
                return redirect(url_for("account"))

    return render_template("account.html")


# ---------- Admin pages ----------

@app.route("/admin")
@admin_required
def admin_dashboard():
    counts = {
        "places":      Place.query.count(),
        "restaurants": Restaurant.query.count(),
        "hotels":      Hotel.query.count(),
        "events":      Event.query.count(),
    }
    return render_template(
        "admin.html",
        counts=counts,
        places=Place.query.all(),
        restaurants=Restaurant.query.all(),
        hotels=Hotel.query.all(),
        events=Event.query.all(),
    )


@app.route("/admin/new/<string:type_>")
@admin_required
def admin_new(type_):
    if type_ not in MODELS:
        abort(404)
    return render_template("admin-edit.html", type_=type_, item=None)


@app.route("/admin/edit/<string:type_>/<string:item_id>")
@admin_required
def admin_edit(type_, item_id):
    model = MODELS.get(type_)
    if not model:
        abort(404)
    item = model.query.get(item_id)
    if not item:
        abort(404)
    return render_template("admin-edit.html", type_=type_, item=item)


@app.post("/admin/save/<string:type_>")
@admin_required
def admin_save(type_):
    model = MODELS.get(type_)
    if not model:
        abort(404)

    item_id = (request.form.get("item_id") or "").strip()
    name = (request.form.get("name") or "").strip()
    city = (request.form.get("city") or "").strip()
    category = (request.form.get("category") or "").strip()
    description = (request.form.get("description") or "").strip()
    image = (request.form.get("image") or "").strip()
    try:
        lat = float(request.form.get("lat") or 33.8547)
        lng = float(request.form.get("lng") or 35.8623)
    except ValueError:
        lat, lng = 33.8547, 35.8623

    if len(name) < 2:
        flash("Name is required.", "error")
        return redirect(request.referrer or url_for("admin_dashboard"))
    if len(description) < 10:
        flash("Description must be at least 10 characters.", "error")
        return redirect(request.referrer or url_for("admin_dashboard"))

    fallback_image = (
        "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3a/"
        "Bsharri_%28Becharre%2C_Bsharre%29_village%2C_Kadisha_Valley%2C_Lebanon.jpg/"
        "1280px-Bsharri_%28Becharre%2C_Bsharre%29_village%2C_Kadisha_Valley%2C_Lebanon.jpg"
    )
    image = image or fallback_image

    # Update existing
    if item_id:
        row = model.query.get(item_id)
        if not row:
            abort(404)
        if type_ == "places":
            row.name = name
            row.region = city
            row.category = (category or "city").lower()
            row.image = image
            row.description = description
            row.lat, row.lng = lat, lng
        elif type_ == "restaurants":
            row.name = name
            row.city = city
            row.cuisine = category or "Lebanese"
            row.description = description
            row.image = image
            row.lat, row.lng = lat, lng
        elif type_ == "hotels":
            row.name = name
            row.city = city
            row.price_range = category or "$$$"
            row.description = description
            row.image = image
            row.lat, row.lng = lat, lng
        elif type_ == "events":
            row.title = name
            row.when = city
            row.category = category or "Festival"
            row.description = description
        db.session.commit()
        flash(f"Updated \"{name}\".", "success")
        return redirect(url_for("admin_dashboard"))

    # Create new
    if type_ == "places":
        row = Place(
            id=make_unique_id(Place, name),
            name=name, region=city,
            category=(category or "city").lower(),
            image=image, description=description,
            lat=lat, lng=lng,
        )
    elif type_ == "restaurants":
        row = Restaurant(
            id=make_unique_id(Restaurant, name),
            name=name, city=city,
            rating=4.5,
            cuisine=category or "Lebanese",
            description=description,
            phone="+961 1 000 000",
            image=image,
            lat=lat, lng=lng,
        )
    elif type_ == "hotels":
        row = Hotel(
            id=make_unique_id(Hotel, name),
            name=name, city=city,
            price_range=category or "$$$",
            description=description,
            amenities="Free Wi-Fi|Restaurant",
            image=image,
            email="reservations@example.com",
            whatsapp="9611000000",
            lat=lat, lng=lng,
        )
    elif type_ == "events":
        row = Event(
            id=make_unique_id(Event, name),
            title=name, when=city,
            category=category or "Festival",
            description=description,
        )
    else:
        abort(404)

    db.session.add(row)
    db.session.commit()
    flash(f"Created \"{name}\".", "success")
    return redirect(url_for("admin_dashboard"))


@app.post("/admin/delete/<string:type_>/<string:item_id>")
@admin_required
def admin_delete(type_, item_id):
    model = MODELS.get(type_)
    if not model:
        abort(404)
    row = model.query.get(item_id)
    if not row:
        abort(404)

    if type_ == "places":
        Favorite.query.filter_by(place_id=item_id).delete()

    db.session.delete(row)
    db.session.commit()
    flash("Item deleted.", "success")
    return redirect(url_for("admin_dashboard"))


# ---------- Boot ----------

with app.app_context():
    db.create_all()
    seed()


if __name__ == "__main__":
    app.run(debug=True)
