from flask import Flask, render_template, jsonify, request, send_from_directory
import random

app = Flask(__name__)

# budget_max = max $ per pax
# rating = Google rating (all 4.0+)
# tags = themes shown on card
RESTAURANTS = [
    # ── Hawker / Local ──
    {"name": "Maxwell Food Centre", "cuisine": "🍚 Hawker", "area": "Tanjong Pagar", "known_for": "Tian Tian Chicken Rice", "budget_max": 15, "rating": 4.3, "tags": ["Iconic", "Local Fave", "Quick Bite"]},
    {"name": "Lau Pa Sat", "cuisine": "🍚 Hawker", "area": "CBD", "known_for": "Satay street at night", "budget_max": 20, "rating": 4.2, "tags": ["Lively", "Night Out", "Local Fave"]},
    {"name": "Tiong Bahru Hawker Centre", "cuisine": "🍚 Hawker", "area": "Tiong Bahru", "known_for": "Chwee kueh & char kway teow", "budget_max": 12, "rating": 4.3, "tags": ["Cheap & Good", "Local Fave", "Quick Bite"]},
    {"name": "Newton Food Centre", "cuisine": "🍚 Hawker", "area": "Newton", "known_for": "Seafood BBQ & satay", "budget_max": 30, "rating": 4.1, "tags": ["Night Out", "Tourist Fave", "Seafood"]},
    {"name": "Chomp Chomp Food Centre", "cuisine": "🍚 Hawker", "area": "Serangoon", "known_for": "BBQ stingray & hokkien mee", "budget_max": 25, "rating": 4.3, "tags": ["Night Out", "Local Fave", "Group Friendly"]},
    {"name": "Amoy Street Food Centre", "cuisine": "🍚 Hawker", "area": "Tanjong Pagar", "known_for": "A Noodle Story Japanese ramen", "budget_max": 15, "rating": 4.3, "tags": ["Cheap & Good", "Hidden Gem", "Queue Worth It"]},
    {"name": "Old Airport Road Food Centre", "cuisine": "🍚 Hawker", "area": "Geylang", "known_for": "Soya sauce chicken & prawn mee", "budget_max": 12, "rating": 4.4, "tags": ["Iconic", "Local Fave", "Highly Rated"]},
    {"name": "Whampoa Drive Makan Place", "cuisine": "🍚 Hawker", "area": "Whampoa", "known_for": "Prawn noodles & rojak", "budget_max": 12, "rating": 4.2, "tags": ["Cheap & Good", "Local Fave", "Hidden Gem"]},

    # ── Chinese ──
    {"name": "Din Tai Fung", "cuisine": "🥢 Chinese", "area": "Multiple outlets", "known_for": "Xiao long bao", "budget_max": 40, "rating": 4.5, "tags": ["Highly Rated", "Group Friendly", "Must-Try"]},
    {"name": "Tim Ho Wan", "cuisine": "🥢 Chinese", "area": "Plaza Singapura", "known_for": "Baked BBQ pork buns", "budget_max": 30, "rating": 4.4, "tags": ["Michelin", "Highly Rated", "Dim Sum"]},
    {"name": "Putien", "cuisine": "🥢 Chinese", "area": "Kitchener Road", "known_for": "Fujian cuisine & lor mee", "budget_max": 40, "rating": 4.5, "tags": ["Michelin", "Highly Rated", "Date Spot"]},
    {"name": "Jumbo Seafood", "cuisine": "🥢 Chinese", "area": "Riverside / East Coast", "known_for": "Chilli crab", "budget_max": 80, "rating": 4.4, "tags": ["Splurge", "Group Friendly", "Iconic"]},
    {"name": "No Signboard Seafood", "cuisine": "🥢 Chinese", "area": "Geylang", "known_for": "White pepper crab", "budget_max": 70, "rating": 4.2, "tags": ["Iconic", "Group Friendly", "Seafood"]},
    {"name": "Paradise Dynasty", "cuisine": "🥢 Chinese", "area": "Ion Orchard", "known_for": "8-colour xiao long bao", "budget_max": 45, "rating": 4.3, "tags": ["Instagrammable", "Must-Try", "Date Spot"]},
    {"name": "Swee Choon Tim Sum", "cuisine": "🥢 Chinese", "area": "Jalan Besar", "known_for": "Late-night dim sum", "budget_max": 25, "rating": 4.4, "tags": ["Night Out", "Local Fave", "Highly Rated"]},
    {"name": "Crystal Jade", "cuisine": "🥢 Chinese", "area": "Multiple outlets", "known_for": "Dim sum & roast meats", "budget_max": 40, "rating": 4.2, "tags": ["Reliable", "Group Friendly", "Dim Sum"]},

    # ── Malay / Indonesian ──
    {"name": "Hajah Maimunah", "cuisine": "🌶️ Malay", "area": "Jalan Pisang", "known_for": "Nasi Padang", "budget_max": 15, "rating": 4.3, "tags": ["Iconic", "Local Fave", "Cheap & Good"]},
    {"name": "Warong Nasi Pariaman", "cuisine": "🌶️ Malay", "area": "North Bridge Road", "known_for": "Nasi Padang since 1948", "budget_max": 15, "rating": 4.4, "tags": ["Iconic", "Highly Rated", "Local Fave"]},
    {"name": "The Banana Leaf Apolo", "cuisine": "🌶️ Malay", "area": "Little India", "known_for": "Fish head curry on banana leaf", "budget_max": 30, "rating": 4.3, "tags": ["Must-Try", "Group Friendly", "Iconic"]},
    {"name": "Rumah Makan Minang", "cuisine": "🌶️ Malay", "area": "Kandahar Street", "known_for": "Rendang & gulai", "budget_max": 20, "rating": 4.2, "tags": ["Hidden Gem", "Local Fave", "Authentic"]},

    # ── Indian ──
    {"name": "Komala Vilas", "cuisine": "🫓 Indian", "area": "Little India", "known_for": "Thali & masala dosa", "budget_max": 15, "rating": 4.2, "tags": ["Vegetarian", "Cheap & Good", "Iconic"]},
    {"name": "Muthu's Curry", "cuisine": "🫓 Indian", "area": "Race Course Road", "known_for": "Fish head curry", "budget_max": 30, "rating": 4.3, "tags": ["Iconic", "Must-Try", "Local Fave"]},
    {"name": "Prata Wala", "cuisine": "🫓 Indian", "area": "Multiple outlets", "known_for": "Roti prata varieties", "budget_max": 15, "rating": 4.1, "tags": ["Cheap & Good", "Quick Bite", "Local Fave"]},
    {"name": "Al-Azhar", "cuisine": "🫓 Indian", "area": "Bedok", "known_for": "Murtabak & briyani", "budget_max": 20, "rating": 4.2, "tags": ["Late Night", "Local Fave", "Authentic"]},
    {"name": "The Curry Culture", "cuisine": "🫓 Indian", "area": "Dempsey", "known_for": "Modern Indian cuisine", "budget_max": 50, "rating": 4.3, "tags": ["Date Spot", "Vibes", "Modern"]},

    # ── Japanese ──
    {"name": "Ippudo", "cuisine": "🍣 Japanese", "area": "Multiple outlets", "known_for": "Hakata tonkotsu ramen", "budget_max": 25, "rating": 4.3, "tags": ["Highly Rated", "Quick Bite", "Comfort Food"]},
    {"name": "Imakatsu", "cuisine": "🍣 Japanese", "area": "Mandarin Gallery", "known_for": "Premium chicken katsu", "budget_max": 35, "rating": 4.4, "tags": ["Highly Rated", "Date Spot", "Must-Try"]},
    {"name": "Tamoya Udon", "cuisine": "🍣 Japanese", "area": "Multiple outlets", "known_for": "Sanuki udon", "budget_max": 20, "rating": 4.2, "tags": ["Cheap & Good", "Quick Bite", "Comfort Food"]},
    {"name": "Yakiniku Like", "cuisine": "🍣 Japanese", "area": "Multiple outlets", "known_for": "Solo yakiniku BBQ", "budget_max": 35, "rating": 4.3, "tags": ["Solo-Friendly", "Fun", "BBQ"]},
    {"name": "Genki Sushi", "cuisine": "🍣 Japanese", "area": "Multiple outlets", "known_for": "Touchscreen conveyor sushi", "budget_max": 30, "rating": 4.1, "tags": ["Fun", "Group Friendly", "Quick Bite"]},
    {"name": "Menya Kokoro", "cuisine": "🍣 Japanese", "area": "Multiple outlets", "known_for": "Maze soba dry ramen", "budget_max": 20, "rating": 4.3, "tags": ["Hidden Gem", "Quick Bite", "Must-Try"]},
    {"name": "Kuriya Japanese Market", "cuisine": "🍣 Japanese", "area": "Great World City", "known_for": "Sashimi & wagyu sets", "budget_max": 80, "rating": 4.4, "tags": ["Splurge", "Date Spot", "Highly Rated"]},

    # ── Korean ──
    {"name": "Ssikkek", "cuisine": "🥩 Korean", "area": "Multiple outlets", "known_for": "All-you-can-eat Korean BBQ", "budget_max": 35, "rating": 4.2, "tags": ["AYCE", "Group Friendly", "Fun"]},
    {"name": "Gen Korean BBQ", "cuisine": "🥩 Korean", "area": "Bugis / Orchard", "known_for": "AYCE Korean BBQ", "budget_max": 40, "rating": 4.2, "tags": ["AYCE", "Group Friendly", "Lively"]},
    {"name": "BonChon", "cuisine": "🥩 Korean", "area": "Multiple outlets", "known_for": "Crispy Korean fried chicken", "budget_max": 25, "rating": 4.3, "tags": ["Comfort Food", "Local Fave", "Must-Try"]},
    {"name": "Seorae", "cuisine": "🥩 Korean", "area": "Multiple outlets", "known_for": "Galmaegi-sal pork skirt steak", "budget_max": 45, "rating": 4.4, "tags": ["Highly Rated", "Date Spot", "Korean BBQ"]},
    {"name": "Kyochon", "cuisine": "🥩 Korean", "area": "Multiple outlets", "known_for": "Honey garlic fried chicken", "budget_max": 25, "rating": 4.2, "tags": ["Comfort Food", "Group Friendly", "Fun"]},
    {"name": "Dolsot House", "cuisine": "🥩 Korean", "area": "Tanjong Pagar", "known_for": "Bibimbap & sundubu jjigae", "budget_max": 25, "rating": 4.1, "tags": ["Authentic", "Comfort Food", "Quick Bite"]},

    # ── Western / Cafe ──
    {"name": "PS.Cafe", "cuisine": "☕ Cafe / Western", "area": "Dempsey / Ann Siang", "known_for": "Truffle shoestring fries & brunch", "budget_max": 60, "rating": 4.3, "tags": ["Cute & Aesthetic", "Date Spot", "Brunch Vibes"]},
    {"name": "Symmetry", "cuisine": "☕ Cafe / Western", "area": "Jalan Kubor", "known_for": "Avocado toast & cocktails", "budget_max": 40, "rating": 4.2, "tags": ["Cute & Aesthetic", "Brunch Vibes", "Instagrammable"]},
    {"name": "Common Man Coffee Roasters", "cuisine": "☕ Cafe / Western", "area": "Martin Road", "known_for": "Specialty coffee & brunch", "budget_max": 35, "rating": 4.4, "tags": ["Highly Rated", "Coffee Lover", "Brunch Vibes"]},
    {"name": "The Feather Blade", "cuisine": "☕ Cafe / Western", "area": "Tras Street", "known_for": "Flat iron steak", "budget_max": 30, "rating": 4.5, "tags": ["Highly Rated", "Cheap & Good", "Must-Try"]},
    {"name": "Shake Shack", "cuisine": "☕ Cafe / Western", "area": "Multiple outlets", "known_for": "ShackBurger & crinkle fries", "budget_max": 25, "rating": 4.3, "tags": ["Comfort Food", "Reliable", "Quick Bite"]},
    {"name": "Five Guys", "cuisine": "☕ Cafe / Western", "area": "Multiple outlets", "known_for": "Build-your-own burgers", "budget_max": 30, "rating": 4.2, "tags": ["Comfort Food", "Filling", "Reliable"]},
    {"name": "Saveur", "cuisine": "☕ Cafe / Western", "area": "Multiple outlets", "known_for": "Affordable French cuisine", "budget_max": 30, "rating": 4.2, "tags": ["Date Spot", "Cheap & Good", "Hidden Gem"]},
    {"name": "The White Rabbit", "cuisine": "☕ Cafe / Western", "area": "Dempsey", "known_for": "European fine dining in a chapel", "budget_max": 100, "rating": 4.4, "tags": ["Splurge", "Date Spot", "Highly Rated"]},
    {"name": "Fatcat Ice Cream Bar", "cuisine": "☕ Cafe / Western", "area": "Bukit Timah", "known_for": "Burgers & ice cream", "budget_max": 25, "rating": 4.3, "tags": ["Cute & Aesthetic", "Fun", "Local Fave"]},

    # ── Italian ──
    {"name": "Peperoni Pizzeria", "cuisine": "🍕 Italian", "area": "Multiple outlets", "known_for": "Neapolitan wood-fired pizza", "budget_max": 35, "rating": 4.3, "tags": ["Group Friendly", "Reliable", "Date Spot"]},
    {"name": "Cicheti", "cuisine": "🍕 Italian", "area": "Kandahar Street", "known_for": "Roman pizza & pasta", "budget_max": 40, "rating": 4.4, "tags": ["Cute & Aesthetic", "Date Spot", "Vibes"]},
    {"name": "Publico", "cuisine": "🍕 Italian", "area": "Robertson Quay", "known_for": "Wood-fired pizza & brunch", "budget_max": 45, "rating": 4.2, "tags": ["Vibes", "Date Spot", "Brunch Vibes"]},
    {"name": "Osteria Mozza", "cuisine": "🍕 Italian", "area": "Marina Bay Sands", "known_for": "Mozzarella bar & pasta", "budget_max": 100, "rating": 4.4, "tags": ["Splurge", "Highly Rated", "Date Spot"]},

    # ── Thai ──
    {"name": "Nakhon Kitchen", "cuisine": "🍜 Thai", "area": "Multiple outlets", "known_for": "Tom yum & green curry", "budget_max": 25, "rating": 4.2, "tags": ["Cheap & Good", "Comfort Food", "Local Fave"]},
    {"name": "Kin Kao", "cuisine": "🍜 Thai", "area": "Robertson Quay", "known_for": "Home-style Thai cooking", "budget_max": 35, "rating": 4.4, "tags": ["Highly Rated", "Authentic", "Date Spot"]},
    {"name": "Nara Thai Cuisine", "cuisine": "🍜 Thai", "area": "Ion Orchard", "known_for": "Thai fine dining", "budget_max": 60, "rating": 4.3, "tags": ["Date Spot", "Vibes", "Instagrammable"]},
    {"name": "Aroy Thai", "cuisine": "🍜 Thai", "area": "Multiple outlets", "known_for": "Pad thai & basil rice", "budget_max": 20, "rating": 4.1, "tags": ["Cheap & Good", "Quick Bite", "Reliable"]},

    # ── Vietnamese ──
    {"name": "An Viet", "cuisine": "🍲 Vietnamese", "area": "Multiple outlets", "known_for": "Bun cha & Vietnamese BBQ", "budget_max": 25, "rating": 4.2, "tags": ["Cheap & Good", "Comfort Food", "Quick Bite"]},
    {"name": "Saigon Bistro", "cuisine": "🍲 Vietnamese", "area": "Duxton Road", "known_for": "Vietnamese street food", "budget_max": 30, "rating": 4.1, "tags": ["Vibes", "Date Spot", "Authentic"]},
    {"name": "Pho Real", "cuisine": "🍲 Vietnamese", "area": "Clarke Quay", "known_for": "Beef pho & banh mi", "budget_max": 25, "rating": 4.1, "tags": ["Comfort Food", "Quick Bite", "Reliable"]},

    # ── Other / Fusion ──
    {"name": "Lucha Loco", "cuisine": "🌮 Fusion", "area": "Duxton Hill", "known_for": "Mexican fusion tacos & margaritas", "budget_max": 50, "rating": 4.3, "tags": ["Fun", "Date Spot", "Lively"]},
    {"name": "Grain Traders", "cuisine": "🌮 Fusion", "area": "One Raffles Place", "known_for": "Build-your-own grain bowls", "budget_max": 20, "rating": 4.2, "tags": ["Healthy", "Quick Bite", "Reliable"]},
    {"name": "SaladStop!", "cuisine": "🌮 Fusion", "area": "Multiple outlets", "known_for": "Custom salad bowls", "budget_max": 18, "rating": 4.0, "tags": ["Healthy", "Quick Bite", "Reliable"]},
    {"name": "Blu Kouzina", "cuisine": "🌮 Fusion", "area": "Rochester Park", "known_for": "Greek food in the park", "budget_max": 55, "rating": 4.4, "tags": ["Hidden Gem", "Cute & Aesthetic", "Date Spot"]},
    {"name": "Fowlboys", "cuisine": "🌮 Fusion", "area": "Haji Lane", "known_for": "Korean-inspired fried chicken", "budget_max": 25, "rating": 4.1, "tags": ["Fun", "Trendy", "Comfort Food"]},
    {"name": "Springleaf Prata Place", "cuisine": "🌮 Fusion", "area": "Upper Thomson", "known_for": "Creative prata flavours", "budget_max": 20, "rating": 4.3, "tags": ["Hidden Gem", "Local Fave", "Must-Try"]},
]

CUISINES = sorted(set(r["cuisine"] for r in RESTAURANTS))


@app.route("/")
def index():
    return render_template("index.html", cuisines=CUISINES)


@app.route("/api/pick")
def pick():
    budget = request.args.get("budget", type=int, default=100)
    cuisine = request.args.get("cuisine", "")
    pool = [r for r in RESTAURANTS if r["budget_max"] <= budget]
    if cuisine and cuisine != "all":
        pool = [r for r in pool if r["cuisine"] == cuisine]
    if not pool:
        return jsonify({"error": "No restaurants match your filters!"}), 404
    r = random.choice(pool)
    return jsonify(r)


@app.route("/sw.js")
def sw():
    return send_from_directory("static", "sw.js", mimetype="application/javascript")


if __name__ == "__main__":
    app.run(debug=True, port=5051)
