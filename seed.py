"""
Arzé — initial database seed.

Runs once on first launch (called from app.py inside an app context).
If a row with the same id already exists it is skipped, so calling
seed() again is safe.

The data here mirrors what used to live in static/js/data.js. After
seeding the database is the single source of truth — data.js no
longer carries the place/restaurant/hotel/event/review arrays.
"""

from models import db, User, Place, Restaurant, Hotel, Event, Review


# Default administrator created on first run.
DEFAULT_ADMIN_EMAIL    = "admin@arze.example"
DEFAULT_ADMIN_PASSWORD = "admin1234"
DEFAULT_ADMIN_NAME     = "Site admin"


# ---------- Image pool (mirrors the IMG object in data.js) ----------

IMG = {
    "baalbek":     "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c9/Temple_of_Bacchus%2C_Baalbek%2C_Lebanon_%2849890013476%29.jpg/960px-Temple_of_Bacchus%2C_Baalbek%2C_Lebanon_%2849890013476%29.jpg",
    "byblos":      "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3c/Byblos_Libanon_2003.JPG/960px-Byblos_Libanon_2003.JPG",
    "byblosCastle":"https://upload.wikimedia.org/wikipedia/commons/thumb/5/5b/Byblos_Castle_2009.jpg/960px-Byblos_Castle_2009.jpg",
    "jeita":       "https://upload.wikimedia.org/wikipedia/commons/thumb/0/09/Upper_Jeita_Grotto.jpg/960px-Upper_Jeita_Grotto.jpg",
    "tyre":        "https://upload.wikimedia.org/wikipedia/commons/thumb/c/cc/SubmergedEgyptianHarbour_TyreSour_Lebanon_RomanDeckert04112019.jpg/960px-SubmergedEgyptianHarbour_TyreSour_Lebanon_RomanDeckert04112019.jpg",
    "cedars":      "https://upload.wikimedia.org/wikipedia/commons/thumb/5/53/Forest_of_The_cedars_of_God.jpg/960px-Forest_of_The_cedars_of_God.jpg",
    "beirut":      "https://upload.wikimedia.org/wikipedia/commons/thumb/1/15/BeirutRaouche.jpg/960px-BeirutRaouche.jpg",
    "harissa":     "https://upload.wikimedia.org/wikipedia/commons/thumb/1/14/Ladylebanon.JPG/960px-Ladylebanon.JPG",
    "qadisha":     "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e2/Qadisha_Valley%2C_Aerial_View_From_Qannoubine_Monastery.jpg/960px-Qadisha_Valley%2C_Aerial_View_From_Qannoubine_Monastery.jpg",
    "anjar":       "https://upload.wikimedia.org/wikipedia/commons/thumb/f/fc/Anjar_vu_du_palais.jpg/1280px-Anjar_vu_du_palais.jpg",
    "anjarCardo":  "https://upload.wikimedia.org/wikipedia/commons/thumb/2/28/Anjar_-_Cardo_vu_du_nord_2.jpg/960px-Anjar_-_Cardo_vu_du_nord_2.jpg",
    "beiteddine":  "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2a/Courtyard_at_Beiteddine_Palace_-_2009.jpg/960px-Courtyard_at_Beiteddine_Palace_-_2009.jpg",
    "bsharri":     "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3a/Bsharri_%28Becharre%2C_Bsharre%29_village%2C_Kadisha_Valley%2C_Lebanon.jpg/1280px-Bsharri_%28Becharre%2C_Bsharre%29_village%2C_Kadisha_Valley%2C_Lebanon.jpg",
    "amin":        "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d5/Mohammad_Al-Amin_Mosque_during_2019_Lebanese_revolution.jpg/1280px-Mohammad_Al-Amin_Mosque_during_2019_Lebanese_revolution.jpg",
    "batroun":     "https://upload.wikimedia.org/wikipedia/commons/thumb/7/70/Batroun_port_IMG_1038.jpg/960px-Batroun_port_IMG_1038.jpg",
    "faraya":      "https://upload.wikimedia.org/wikipedia/commons/thumb/3/33/Montagnes_Faraya.jpg/960px-Montagnes_Faraya.jpg",
    "sursock":     "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4e/Sursock_Palace_in_Achrafieh%2C_Beirut.jpg/960px-Sursock_Palace_in_Achrafieh%2C_Beirut.jpg",
    "sursockH":    "https://upload.wikimedia.org/wikipedia/commons/thumb/b/bc/Sursock_house.jpg/960px-Sursock_house.jpg",
    "beirutSea":   "https://upload.wikimedia.org/wikipedia/commons/thumb/c/ce/Beirut_close_to_plane_descent.jpg/960px-Beirut_close_to_plane_descent.jpg",
    "jounieh":     "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b0/Jounieh-from-Harissa.jpg/960px-Jounieh-from-Harissa.jpg",
    "achrafieh":   "https://upload.wikimedia.org/wikipedia/commons/thumb/d/dc/Zahrat_al_Ihsan_Street%2C_Achrafieh%2C_Beirut.jpg/960px-Zahrat_al_Ihsan_Street%2C_Achrafieh%2C_Beirut.jpg",
    "mezze":       "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Petra_metzes.jpg/960px-Petra_metzes.jpg",
    "mezze2":      "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f1/Lunch_met_het_gerecht_Meze%2C_Bestanddeelnr_255-6517.jpg/960px-Lunch_met_het_gerecht_Meze%2C_Bestanddeelnr_255-6517.jpg",
    "shawarma":    "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e3/%D0%A8%D0%B0%D1%83%D1%80%D0%BC%D0%B0_6.jpg/960px-%D0%A8%D0%B0%D1%83%D1%80%D0%BC%D0%B0_6.jpg",
}


# ---------- Places ----------

PLACES = [
    {"id": "baalbek",       "name": "Baalbek",                     "region": "Beqaa Valley",         "category": "history",   "image": IMG["baalbek"],     "description": "Towering Roman ruins of the Temple of Jupiter and Bacchus — among the largest and best-preserved of the ancient world.", "lat": 34.0064, "lng": 36.2039},
    {"id": "byblos",        "name": "Byblos (Jbeil)",              "region": "Mount Lebanon coast",  "category": "history",   "image": IMG["byblos"],      "description": "One of the oldest continuously inhabited cities on Earth — a Phoenician port with a charming old souk and crusader castle.", "lat": 34.1232, "lng": 35.6479},
    {"id": "jeita",         "name": "Jeita Grotto",                "region": "Keserwan",             "category": "nature",    "image": IMG["jeita"],       "description": "A breathtaking system of crystalline limestone caves with an underground river — a finalist of the New 7 Wonders of Nature.", "lat": 33.9425, "lng": 35.6418},
    {"id": "tyre",          "name": "Tyre (Sour)",                 "region": "South Lebanon",        "category": "beaches",   "image": IMG["tyre"],        "description": "A UNESCO World Heritage site of Roman ruins, a Phoenician harbor, and quiet golden beaches in the south.", "lat": 33.2705, "lng": 35.2038},
    {"id": "cedars",        "name": "Cedars of God",               "region": "Bsharri, North Lebanon","category": "nature",   "image": IMG["cedars"],      "description": "Ancient cedar forest at 2,000 m — the very symbol of Lebanon and one of the last remnants of the legendary biblical groves.", "lat": 34.2486, "lng": 36.0490},
    {"id": "beirut",        "name": "Beirut Downtown",             "region": "Beirut",               "category": "city",      "image": IMG["beirut"],      "description": "From the Corniche and Pigeon Rocks to Gemmayzeh nightlife and the National Museum — a vibrant Mediterranean capital.", "lat": 33.8908, "lng": 35.4811},
    {"id": "harissa",       "name": "Our Lady of Lebanon",         "region": "Harissa",              "category": "religious", "image": IMG["harissa"],     "description": "Iconic hilltop shrine reached by a scenic cable car (téléphérique) with sweeping views over the Bay of Jounieh.", "lat": 33.9836, "lng": 35.6450},
    {"id": "qadisha",       "name": "Qadisha Valley",              "region": "North Lebanon",        "category": "nature",    "image": IMG["qadisha"],     "description": "A sacred valley of monasteries carved into cliffs, waterfalls, and hiking trails through some of Lebanon's wildest landscape.", "lat": 34.2517, "lng": 35.9700},
    {"id": "anjar",         "name": "Anjar",                       "region": "Beqaa Valley",         "category": "history",   "image": IMG["anjar"],       "description": "UNESCO-listed 8th-century Umayyad ruins — a rare and remarkably preserved Islamic city with grand colonnaded streets.", "lat": 33.7257, "lng": 35.9314},
    {"id": "sidon",         "name": "Sidon Sea Castle",            "region": "Saida, South Lebanon", "category": "history",   "image": IMG["byblosCastle"],"description": "A 13th-century crusader fortress on a tiny island, linked to the old city of Saida by a stone causeway.", "lat": 33.5639, "lng": 35.3697},
    {"id": "beiteddine",    "name": "Beiteddine Palace",           "region": "Chouf",                "category": "history",   "image": IMG["beiteddine"],  "description": "A stunning 19th-century Ottoman palace with mosaic courtyards, hammams, and terraced mountain gardens.", "lat": 33.6989, "lng": 35.5778},
    {"id": "tripoli",       "name": "Tripoli Old City",            "region": "North Lebanon",        "category": "city",      "image": IMG["byblosCastle"],"description": "Lebanon's second city — a maze of medieval souks, mosques, hammams, and the imposing Citadel of Raymond de Saint-Gilles.", "lat": 34.4367, "lng": 35.8497},
    {"id": "batroun",       "name": "Batroun Old Town",            "region": "North Lebanon coast",  "category": "beaches",   "image": IMG["batroun"],     "description": "A photogenic seaside town with Phoenician sea walls, lemonade stands, beach clubs and lively summer nights.", "lat": 34.2553, "lng": 35.6581},
    {"id": "faraya",        "name": "Faraya–Mzaar",                "region": "Mount Lebanon",        "category": "nature",    "image": IMG["faraya"],      "description": "Lebanon's largest ski area — alpine slopes in winter and cool hiking trails in summer, all an hour from Beirut.", "lat": 33.9784, "lng": 35.7716},
    {"id": "annaya",        "name": "Saint Charbel Monastery",     "region": "Annaya, Mount Lebanon","category": "religious", "image": IMG["qadisha"],     "description": "The pilgrimage monastery of Saint Charbel, one of the most beloved saints in the Maronite Christian tradition.", "lat": 34.1219, "lng": 35.7383},
    {"id": "amin-mosque",   "name": "Mohammad al-Amin Mosque",     "region": "Beirut",               "category": "religious", "image": IMG["amin"],        "description": "Beirut's grand modern mosque with sky-blue domes, standing next to the old Saint George Cathedral downtown.", "lat": 33.8951, "lng": 35.5081},
    {"id": "chouf-reserve", "name": "Chouf Cedar Reserve",         "region": "Chouf Mountains",      "category": "nature",    "image": IMG["cedars"],      "description": "The largest nature reserve in Lebanon — vast cedar forests, hiking trails, and wildflower meadows in the Chouf.", "lat": 33.7000, "lng": 35.7167},
    {"id": "tannourine",    "name": "Tannourine Cedars",           "region": "Batroun district",     "category": "nature",    "image": IMG["cedars"],      "description": "A protected cedar forest tucked into the mountains above Tannourine — quieter than the famous Cedars of God.", "lat": 34.2103, "lng": 35.9272},
    {"id": "balaa",         "name": "Balaa Gorge (Three Bridges)", "region": "Tannourine",           "category": "nature",    "image": IMG["qadisha"],     "description": "A dramatic limestone sinkhole spanned by three natural rock bridges — one of Lebanon's most spectacular geological wonders.", "lat": 34.2079, "lng": 35.9111},
    {"id": "deir-el-qamar", "name": "Deir el Qamar",               "region": "Chouf",                "category": "history",   "image": IMG["beiteddine"],  "description": "A picturesque mountain village of red-tile roofs, old palaces, and ancient mosques — the historic capital of Mount Lebanon.", "lat": 33.6927, "lng": 35.5658},
    {"id": "bcharre",       "name": "Bcharre & Gibran Museum",     "region": "North Lebanon",        "category": "city",      "image": IMG["bsharri"],     "description": "Hometown of the poet Khalil Gibran, perched above the Qadisha Valley — visit the museum housing his paintings and personal effects.", "lat": 34.2503, "lng": 36.0103},
    {"id": "byblos-souk",   "name": "Byblos Old Souk",             "region": "Jbeil",                "category": "city",      "image": IMG["byblos"],      "description": "A pretty cobblestoned market with cafes, artisan shops, and the warm Mediterranean glow of an ancient harbour town.", "lat": 34.1218, "lng": 35.6469},
]


# ---------- Restaurants ----------

RESTAURANTS = [
    {"id": "em-sherif",       "name": "Em Sherif",                  "city": "Beirut (Achrafieh)",  "rating": 4.8, "cuisine": "Traditional Lebanese",    "description": "A refined, set-menu mezze experience in a jewel-box dining room — Lebanese hospitality at its finest.",            "phone": "+961 1 322 722", "image": IMG["mezze"],      "lat": 33.8836, "lng": 35.5236},
    {"id": "tawlet",          "name": "Tawlet",                     "city": "Beirut (Mar Mikhael)","rating": 4.7, "cuisine": "Farm-to-table regional",  "description": "A different home cook each day prepares dishes from their village. A delicious tour of Lebanon's regions.",        "phone": "+961 1 448 129", "image": IMG["mezze2"],     "lat": 33.8956, "lng": 35.5179},
    {"id": "pepe-byblos",     "name": "Pepe Abed Fishing Club",     "city": "Byblos",              "rating": 4.6, "cuisine": "Seafood",                  "description": "Legendary harborside spot serving the day's catch grilled simply beside ancient Phoenician stones.",                "phone": "+961 9 540 213", "image": IMG["byblosCastle"],"lat": 34.1216, "lng": 35.6451},
    {"id": "al-falamanki",    "name": "Al Falamanki",               "city": "Beirut (Sodeco)",     "rating": 4.5, "cuisine": "Lebanese café",            "description": "A buzzing garden café for mezze, arguileh, backgammon, and people-watching late into the night.",                   "phone": "+961 1 612 333", "image": IMG["achrafieh"],  "lat": 33.8843, "lng": 35.5163},
    {"id": "mhanna-sur-mer",  "name": "Mhanna Sur Mer",             "city": "Batroun",             "rating": 4.6, "cuisine": "Seafood, Lebanese",        "description": "Toes-in-the-sand seafood mezze on a quiet stretch of northern coast — perfect for long, sunny lunches.",            "phone": "+961 6 740 211", "image": IMG["batroun"],    "lat": 34.2575, "lng": 35.6580},
    {"id": "al-saha",         "name": "Al Saha Traditional Village","city": "Beirut",              "rating": 4.4, "cuisine": "Lebanese village",         "description": "A recreated Lebanese village setting with classic dishes — great for families and first-time visitors.",            "phone": "+961 1 380 800", "image": IMG["anjarCardo"], "lat": 33.8615, "lng": 35.5026},
    {"id": "babel-bay",       "name": "Babel Bay",                  "city": "Dbayeh",              "rating": 4.6, "cuisine": "Lebanese, Seafood",        "description": "Modern Lebanese plates and seafood mezze with a sparkling view of the Mediterranean from the marina.",              "phone": "+961 4 444 470", "image": IMG["beirutSea"],  "lat": 33.9404, "lng": 35.6072},
    {"id": "mayrig",          "name": "Mayrig",                     "city": "Beirut (Gemmayzeh)",  "rating": 4.6, "cuisine": "Armenian-Lebanese",        "description": "Heirloom Armenian recipes in a beautifully restored Beirut house — try the soujouk and mante.",                     "phone": "+961 1 572 121", "image": IMG["mezze"],      "lat": 33.8959, "lng": 35.5184},
    {"id": "burj-el-hamam",   "name": "Burj el Hamam",              "city": "Dbayeh",              "rating": 4.5, "cuisine": "Lebanese",                 "description": "A grand-scale Lebanese feast experience — endless mezze and grilled mains in a polished waterfront setting.",        "phone": "+961 4 522 222", "image": IMG["jounieh"],    "lat": 33.9433, "lng": 35.6058},
    {"id": "le-chef",         "name": "Le Chef",                    "city": "Beirut (Gemmayzeh)",  "rating": 4.4, "cuisine": "Home-style Lebanese",      "description": "A tiny, beloved family-run diner serving daily home cooking — a Beirut institution since the 1960s.",               "phone": "+961 1 446 769", "image": IMG["achrafieh"],  "lat": 33.8959, "lng": 35.5168},
    {"id": "abdel-wahab",     "name": "Abdel Wahab el Inglizi",     "city": "Beirut (Achrafieh)",  "rating": 4.6, "cuisine": "Traditional Lebanese",    "description": "A 1940s heritage house turned restaurant — classic Lebanese mezze in a calm, leafy courtyard.",                      "phone": "+961 1 200 550", "image": IMG["mezze2"],     "lat": 33.8867, "lng": 35.5236},
    {"id": "liza",            "name": "Liza",                       "city": "Beirut (Achrafieh)",  "rating": 4.6, "cuisine": "Modern Lebanese",          "description": "Elegant, pastel-toned Lebanese cuisine inside a restored 19th-century mansion — refined and Instagram-perfect.",     "phone": "+961 1 208 108", "image": IMG["sursock"],    "lat": 33.8867, "lng": 35.5174},
    {"id": "onno",            "name": "Onno",                       "city": "Beirut (Mar Mikhael)","rating": 4.5, "cuisine": "Armenian",                 "description": "A neighborhood Armenian spot with tightly spaced tables, lively energy and unmissable raw kibbeh.",                  "phone": "+961 1 442 244", "image": IMG["mezze"],      "lat": 33.8946, "lng": 35.5252},
    {"id": "sultan-brahim",   "name": "Sultan Brahim",              "city": "Maameltein",          "rating": 4.7, "cuisine": "Seafood",                  "description": "Refined seafood institution overlooking the bay — fresh fish, classic Lebanese mezze, and impeccable service.",      "phone": "+961 9 932 555", "image": IMG["jounieh"],    "lat": 34.0083, "lng": 35.6442},
    {"id": "em-nazih",        "name": "Em Nazih",                   "city": "Beirut (Gemmayzeh)",  "rating": 4.3, "cuisine": "Lebanese guest-house",     "description": "Generous home-style mezze served in the courtyard of a charming traditional house — relaxed and welcoming.",         "phone": "+961 1 562 727", "image": IMG["achrafieh"],  "lat": 33.8964, "lng": 35.5194},
    {"id": "mounir",          "name": "Mounir",                     "city": "Broumana",            "rating": 4.7, "cuisine": "Lebanese",                 "description": "A mountain-side legend — terraced gardens, panoramic views, and traditional Lebanese cuisine done flawlessly.",      "phone": "+961 4 873 900", "image": IMG["beiteddine"], "lat": 33.8800, "lng": 35.6406},
    {"id": "couqley",         "name": "Couqley",                    "city": "Beirut (Mar Mikhael)","rating": 4.5, "cuisine": "French bistro",            "description": "A bustling French bistro — steak frites, escargot and a generous wine list, with classic Parisian energy.",         "phone": "+961 1 442 575", "image": IMG["achrafieh"],  "lat": 33.8964, "lng": 35.5189},
    {"id": "kababji",         "name": "Kababji",                    "city": "Beirut (Verdun)",     "rating": 4.2, "cuisine": "Lebanese grill",           "description": "Reliable, family-friendly Lebanese grill — manakish, mixed grills, and mezze across multiple branches in Lebanon.", "phone": "+961 1 805 805", "image": IMG["shawarma"],   "lat": 33.8722, "lng": 35.4856},
    {"id": "roadster",        "name": "Roadster Diner",             "city": "Beirut (Mar Mikhael)","rating": 4.3, "cuisine": "American-Lebanese diner",  "description": "Beirut's homegrown diner — burgers, salads and milkshakes done with care, packed late into the night.",             "phone": "+961 1 264 444", "image": IMG["beirutSea"],  "lat": 33.8945, "lng": 35.5238},
    {"id": "tmarbouta",       "name": "T-Marbouta",                 "city": "Beirut (Hamra)",      "rating": 4.4, "cuisine": "Modern Lebanese",          "description": "A young, creative kitchen turning out modern Lebanese plates and seasonal mezze in lively Hamra.",                   "phone": "+961 1 350 274", "image": IMG["mezze2"],     "lat": 33.8978, "lng": 35.4830},
]


# ---------- Hotels ----------

HOTELS = [
    {"id": "phoenicia-beirut",   "name": "Phoenicia Hotel",              "city": "Beirut",            "price_range": "$$$$", "description": "Iconic five-star landmark on the Beirut seafront with sweeping Mediterranean views and timeless service.", "amenities": ["Sea view", "Pool", "Spa", "Fine dining", "Free Wi-Fi"], "image": IMG["beirutSea"], "email": "reservations@phoeniciabeirut.example", "whatsapp": "9611369100", "lat": 33.9007, "lng": 35.4880},
    {"id": "four-seasons-beirut","name": "Four Seasons Hotel Beirut",    "city": "Beirut",            "price_range": "$$$$", "description": "Modern luxury on the Zaitunay Bay marina — rooftop pool with panoramic city and sea views, refined dining.", "amenities": ["Marina view", "Rooftop pool", "Spa", "Fine dining"],     "image": IMG["beirut"],    "email": "reservations@fourseasons.example",     "whatsapp": "9611761000", "lat": 33.9034, "lng": 35.5009},
    {"id": "le-gray-beirut",     "name": "Le Gray Beirut",               "city": "Beirut (Downtown)", "price_range": "$$$$", "description": "A sleek design hotel right on Martyrs' Square, with art-filled suites and a popular rooftop pool bar.",      "amenities": ["Rooftop pool", "Spa", "Bar", "City view"],               "image": IMG["amin"],      "email": "reservations@legraybeirut.example",    "whatsapp": "9619971111", "lat": 33.8965, "lng": 35.5067},
    {"id": "movenpick-beirut",   "name": "Mövenpick Hotel Beirut",       "city": "Beirut (Raouché)",  "price_range": "$$$",  "description": "Resort-style five-star at the western tip of the city — private beach, pools, and views of Pigeon Rocks.",    "amenities": ["Private beach", "Pools", "Spa", "Sea view"],             "image": IMG["beirut"],    "email": "reservations@movenpick.example",       "whatsapp": "9611869666", "lat": 33.8857, "lng": 35.4754},
    {"id": "albergo",            "name": "Hotel Albergo",                "city": "Beirut (Achrafieh)","price_range": "$$$$", "description": "A jewel-box boutique hotel in elegant Achrafieh — antique-filled suites and a celebrated rooftop terrace.","amenities": ["Boutique suites", "Rooftop bar", "Pool", "Concierge"],   "image": IMG["sursock"],   "email": "info@albergobeirut.example",           "whatsapp": "9611339797", "lat": 33.8854, "lng": 35.5266},
    {"id": "byblos-sur-mer",     "name": "Byblos Sur Mer",               "city": "Byblos",            "price_range": "$$$",  "description": "A waterside escape steps from the ancient harbor — sunset balconies and breezy seafood lunches.",          "amenities": ["Harbor view", "Restaurant", "Beach access", "Free Wi-Fi"],"image": IMG["jounieh"],   "email": "stay@bybloshotel.example",             "whatsapp": "9619548000", "lat": 34.1229, "lng": 35.6447},
    {"id": "mir-amin",           "name": "Mir Amin Palace",              "city": "Beiteddine, Chouf", "price_range": "$$$",  "description": "A 19th-century mountain palace turned hotel — Ottoman arches, cool gardens, and sweeping valley views.",   "amenities": ["Historic palace", "Pool", "Gardens", "Restaurant"],      "image": IMG["beiteddine"],"email": "reservations@miraminpalace.example",   "whatsapp": "9615501315", "lat": 33.6968, "lng": 35.5754},
    {"id": "mzaar",              "name": "InterContinental Mzaar",       "city": "Faraya–Mzaar",      "price_range": "$$$$", "description": "A ski-in alpine retreat in the Mount Lebanon range — fireplaces, spa, and easy slope access in winter.",    "amenities": ["Ski-in/Ski-out", "Spa", "Heated pool", "Mountain view"], "image": IMG["faraya"],    "email": "reservations@mzaar.example",           "whatsapp": "9619340100", "lat": 33.9784, "lng": 35.7716},
    {"id": "grand-hills",        "name": "Grand Hills Hotel & Spa",      "city": "Broumana",          "price_range": "$$$$", "description": "A pine-scented mountain hideaway above Beirut — sprawling gardens, indoor and outdoor pools, and a famous spa.","amenities": ["Mountain view", "Spa", "Pools", "Tennis", "Gardens"],   "image": IMG["faraya"],    "email": "reservations@grandhills.example",      "whatsapp": "9614862888", "lat": 33.8825, "lng": 35.6431},
    {"id": "arnaoon",            "name": "Arnaoon Village",              "city": "Batroun",           "price_range": "$$",   "description": "A charming heritage stone village hotel surrounded by citrus groves — peaceful, photogenic, and authentic.","amenities": ["Stone cottages", "Pool", "Orchard", "Breakfast included"],"image": IMG["sursockH"],  "email": "hello@arnaoonvillage.example",         "whatsapp": "9613201234", "lat": 34.2530, "lng": 35.6750},
]


# ---------- Events ----------

EVENTS = [
    {"id": "spring",              "title": "Best Spring Travel Season",     "when": "April – June",       "category": "Season",   "description": "Wildflowers bloom across the mountains, weather is mild, and the coast and ruins are at their most pleasant."},
    {"id": "baalbek-festival",    "title": "Baalbek International Festival","when": "July – August",      "category": "Festival", "description": "World-class music and theatre performances staged inside the floodlit Roman temples — a once-in-a-lifetime concert."},
    {"id": "byblos-festival",     "title": "Byblos International Festival", "when": "July – August",      "category": "Festival", "description": "Open-air concerts in the ancient harbor town, drawing international and Arab artists each summer."},
    {"id": "beiteddine-festival", "title": "Beiteddine Art Festival",       "when": "July – August",      "category": "Festival", "description": "Classical music, opera, jazz, and dance staged inside the Ottoman-era Beiteddine Palace courtyard."},
    {"id": "summer-beach",        "title": "Best Summer Beach Season",      "when": "June – September",   "category": "Season",   "description": "Long, sunny days for beach clubs in Batroun and Jbeil, island day trips, and golden Mediterranean swims."},
    {"id": "independence",        "title": "Independence Day",              "when": "November 22",        "category": "National", "description": "Lebanon celebrates its 1943 independence with parades, flags across the country, and patriotic festivities."},
    {"id": "christmas",           "title": "Christmas & New Year",          "when": "December – January", "category": "Holiday",  "description": "Glowing village squares, towering Christmas trees, midnight masses, and unforgettable New Year's celebrations."},
]


# ---------- Reviews (sample) ----------

REVIEWS = [
    {"name": "Sara M.",   "target": "Baalbek",          "rating": 5, "comment": "Walking between those temple columns at sunset was the most magical moment of my entire trip.", "date": "2026-04-12"},
    {"name": "Daniel K.", "target": "Em Sherif",        "rating": 5, "comment": "A 25-dish mezze parade. Every plate was thoughtful, beautiful, and absolutely delicious.",       "date": "2026-03-28"},
    {"name": "Layla A.",  "target": "Cedars of God",    "rating": 4, "comment": "The forest is small but ancient and incredibly peaceful. Wear warm layers even in spring!",      "date": "2026-05-02"},
    {"name": "Yusuf R.",  "target": "Byblos (Jbeil)",   "rating": 5, "comment": "The old souk + harbor at golden hour felt like stepping through 7,000 years of history at once.","date": "2026-05-15"},
]


# ---------- Seed entry point ----------

def seed():
    """Insert the default rows into the database if they aren't there yet."""

    # Default admin
    if not User.query.filter_by(email=DEFAULT_ADMIN_EMAIL).first():
        admin = User(fullname=DEFAULT_ADMIN_NAME,
                     email=DEFAULT_ADMIN_EMAIL,
                     is_admin=True)
        admin.set_password(DEFAULT_ADMIN_PASSWORD)
        db.session.add(admin)

    # Places
    for p in PLACES:
        if not Place.query.get(p["id"]):
            db.session.add(Place(**p))

    # Restaurants
    for r in RESTAURANTS:
        if not Restaurant.query.get(r["id"]):
            db.session.add(Restaurant(**r))

    # Hotels — flatten the amenities list into the "|"-joined column
    for h in HOTELS:
        if not Hotel.query.get(h["id"]):
            row = dict(h)
            row["amenities"] = "|".join(row["amenities"])
            db.session.add(Hotel(**row))

    # Events
    for e in EVENTS:
        if not Event.query.get(e["id"]):
            db.session.add(Event(**e))

    # Reviews — seed only when the table is empty (no natural id to dedupe on)
    if Review.query.count() == 0:
        for rev in REVIEWS:
            db.session.add(Review(**rev))

    db.session.commit()
