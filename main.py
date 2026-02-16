from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Change this in production!

# Dummy credentials
USERNAME = "salah"
PASSWORD = "password"

# --- MOCK DATA STORAGE (In-memory) ---

# News Data
# News Data
# News Data
NEWS_DATA = [
    # --- SALAH'S POSTS ---
    {
        "id": 1,
        "author": "salah",
        "tag": "Programming",
        "title": "Started Learning Flask Framework",
        "date": "Feb 12, 2026",
        "read_time": "3 min read",
        "icon": "💻",
        "image": "https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=800&q=80",
        "content": "Built my first Flask web application with login authentication, templates, and routing. The journey into web development continues!",
        "likes": 12,
        "banner_class": "banner-1",
        "tag_class": "tag-1"
    },
    {
        "id": 2,
        "author": "salah",
        "tag": "Sports",
        "title": "Football Season Highlights",
        "date": "Feb 10, 2026",
        "read_time": "5 min read",
        "icon": "⚽",
        "image": "https://images.unsplash.com/photo-1579952363873-27f3bade9f55?auto=format&fit=crop&w=800&q=80",
        "content": "What an incredible football season it has been! Great goals, memorable matches, and unforgettable moments on the pitch.",
        "likes": 28,
        "banner_class": "banner-2",
        "tag_class": "tag-2"
    },
    {
        "id": 3,
        "author": "salah",
        "tag": "Travel",
        "title": "Dream Destinations for 2026",
        "date": "Feb 8, 2026",
        "read_time": "4 min read",
        "icon": "✈️",
        "image": "https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1?auto=format&fit=crop&w=800&q=80",
        "content": "Planning my travel bucket list for the year. From historic cities to tropical beaches, there's so much to explore!",
        "likes": 15,
        "banner_class": "banner-3",
        "tag_class": "tag-3"
    },
    {
        "id": 4,
        "author": "salah",
        "tag": "Life Update",
        "title": "Turning 17 — A New Chapter",
        "date": "Feb 5, 2026",
        "read_time": "6 min read",
        "icon": "🚀",
        "image": "https://images.unsplash.com/photo-1506784983877-45594efa4cbe?auto=format&fit=crop&w=800&q=80",
        "content": "Reflecting on the past year and setting ambitious goals for the future. This is going to be an amazing year of growth and learning.",
        "likes": 42,
        "banner_class": "banner-4",
        "tag_class": "tag-4"
    },
    # --- AHMED'S POSTS ---
    {
        "id": 5,
        "author": "ahmed",
        "tag": "Gym & Fitness",
        "title": "Hit a New PR Today! 🏋️",
        "date": "Feb 15, 2026",
        "read_time": "1 min read",
        "icon": "💪",
        "image": "https://images.unsplash.com/photo-1526506118085-60ce8714f8c5?auto=format&fit=crop&w=800&q=80",
        "content": "Finally bench pressed 100kg! The pump was insane today. Hard work and consistency is key. No pain, no gain. #GymLife #Bodybuilding",
        "likes": 55,
        "banner_class": "banner-1",
        "tag_class": "tag-1"
    },
    {
        "id": 6,
        "author": "ahmed",
        "tag": "School Life",
        "title": "Math Exam Prep 📚",
        "date": "Feb 14, 2026",
        "read_time": "2 min read",
        "icon": "📝",
        "image": "https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?auto=format&fit=crop&w=800&q=80",
        "content": "Studying hard for the upcoming calculus exam. Balancing gym and school is tough but worth it.",
        "likes": 30,
        "banner_class": "banner-2",
        "tag_class": "tag-2"
    }
]

# Comments: list of dicts {id, news_id, author, text, likes}
COMMENTS = [
    {"id": 1, "news_id": 1, "author": "Alice", "text": "Great job on starting Flask! It's super powerful.", "likes": 3},
    {"id": 2, "news_id": 1, "author": "Bob", "text": "Can't wait to see what you build next!", "likes": 1},
    {"id": 3, "news_id": 2, "author": "Coach", "text": "Keep up the hard work on the field!", "likes": 5},
    {"id": 4, "news_id": 4, "author": "Sarah", "text": "Happy Birthday! 17 is a great age.", "likes": 10},
    {"id": 5, "news_id": 5, "author": "GymBuddy", "text": "Light weight baby! Looking huge! 💪", "likes": 8},
    {"id": 6, "news_id": 5, "author": "Samir", "text": "Bro, those gains are insane! What's your secret?", "likes": 12},
    {"id": 7, "news_id": 5, "author": "BigRon", "text": "Yeah buddy! Nice lift.", "likes": 15},
    {"id": 8, "news_id": 5, "author": "Coach Mike", "text": "Form looking solid. You're getting stronger every week.", "likes": 6},
    {"id": 9, "news_id": 5, "author": "BeastMode", "text": "Massive! Keep eating and lifting heavy.", "likes": 9},
]

# --- ROUTES ---

@app.context_processor
def inject_user():
    """Inject 'user' into all templates."""
    return dict(user=session.get("user"))

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ahmed")
def ahmed_news():
    if "user" not in session:
        return redirect(url_for("login"))
        
    news_with_comments = []
    # Filter for Ahmed's posts
    ahmed_posts = [n for n in NEWS_DATA if n.get("author") == "ahmed"]
    
    for news in ahmed_posts:
        item_comments = [c for c in COMMENTS if c["news_id"] == news["id"]]
        news_item = news.copy()
        news_item["comments"] = item_comments
        news_with_comments.append(news_item)
        
    return render_template("ahmed.html", news_data=news_with_comments)

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"]
        if user == USERNAME and pwd == PASSWORD:
            session["user"] = user
            return redirect(url_for("salah_news"))
        else:
            error = "Invalid username or password. Please try again."
    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("index"))

@app.route("/salah")
def salah_news():
    if "user" not in session:
        return redirect(url_for("login"))
    
    # Filter comments for each news item to pass organized data
    news_with_comments = []
    for news in NEWS_DATA:
        # Get comments for this specific news item
        item_comments = [c for c in COMMENTS if c["news_id"] == news["id"]]
        # Create a copy so we don't mutate original structure unexpectedly if we modify it later
        news_item = news.copy()
        news_item["comments"] = item_comments
        news_with_comments.append(news_item)
        
    return render_template("salah.html", news_data=news_with_comments)

@app.route("/add_comment/<int:news_id>", methods=["POST"])
def add_comment(news_id):
    if "user" not in session:
        return redirect(url_for("login"))
    
    comment_text = request.form.get("comment")
    if comment_text:
        new_id = len(COMMENTS) + 1
        COMMENTS.append({
            "id": new_id,
            "news_id": news_id,
            "author": session["user"], # The logged-in user
            "text": comment_text,
            "likes": 0
        })
    return redirect(request.referrer or url_for("salah_news"))

@app.route("/react/<string:item_type>/<int:item_id>")
def react(item_type, item_id):
    if "user" not in session:
        return redirect(url_for("login"))

    if item_type == "news":
        for news in NEWS_DATA:
            if news["id"] == item_id:
                news["likes"] += 1
                break
    elif item_type == "comment":
        for comment in COMMENTS:
            if comment["id"] == item_id:
                comment["likes"] += 1
                break
                
    return redirect(request.referrer or url_for("salah_news"))

if __name__ == "__main__":
    app.run(debug=True)
