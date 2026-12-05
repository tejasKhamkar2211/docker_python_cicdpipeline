
from flask import Flask, render_template

app = Flask(__name__)

destinations = [
    {
        "name": "Taj Mahal",
        "state": "Agra, Uttar Pradesh",
        "category": "Heritage",
        "description": "Discover India's iconic monument of love and magnificent Mughal architecture.",
        "season": "October - March",
        "image": "https://images.unsplash.com/photo-1564507592333-c60657eea523?auto=format&fit=crop&w=1000&q=85",
        "emoji": "🏛️"
    },
    {
        "name": "Kerala Backwaters",
        "state": "Alleppey, Kerala",
        "category": "Nature",
        "description": "Experience peaceful houseboat journeys through beautiful green waterways.",
        "season": "September - March",
        "image": "https://keral-tourism.weebly.com/blog/kerala-tour-packages-a-journey-for-natural-beauty-in-kerala",
        "emoji": "🌴"
    },
    {
        "name": "Jaipur",
        "state": "Rajasthan",
        "category": "Heritage",
        "description": "Explore royal palaces, beautiful forts and colourful traditional markets.",
        "season": "October - March",
        "image": "https://images.unsplash.com/photo-1599661046827-dacff0c0f09a?auto=format&fit=crop&w=1000&q=85",
        "emoji": "🏰"
    },
    {
        "name": "Goa Beaches",
        "state": "Goa",
        "category": "Beaches",
        "description": "Enjoy golden beaches, coastal sunsets and tropical adventures.",
        "season": "November - February",
        "image": "https://images.unsplash.com/photo-1512343879784-a960bf40e7f2?auto=format&fit=crop&w=1000&q=85",
        "emoji": "🏖️"
    },
    {
        "name": "Ladakh",
        "state": "Ladakh",
        "category": "Mountains",
        "description": "Discover Himalayan landscapes, monasteries and beautiful mountain lakes.",
        "season": "May - September",
        "image": "https://images.unsplash.com/photo-1626621341517-bbf3d9990a23?auto=format&fit=crop&w=1000&q=85",
        "emoji": "🏔️"
    },
    {
        "name": "Varanasi",
        "state": "Uttar Pradesh",
        "category": "Spiritual",
        "description": "Experience ancient ghats, spiritual traditions and the Ganga Aarti.",
        "season": "October - March",
        "image": "https://images.unsplash.com/photo-1561361513-2d000a50f0dc?auto=format&fit=crop&w=1000&q=85",
        "emoji": "🪔"
    },
    {
        "name": "Hampi",
        "state": "Karnataka",
        "category": "Heritage",
        "description": "Explore ancient temples and spectacular Vijayanagara ruins.",
        "season": "October - February",
        "image": "https://images.unsplash.com/photo-1606293926075-69a00dbfde81?auto=format&fit=crop&w=1000&q=85",
        "emoji": "🛕"
    },
    {
        "name": "Meghalaya",
        "state": "Meghalaya",
        "category": "Nature",
        "description": "Discover waterfalls, misty mountains and spectacular green valleys.",
        "season": "October - April",
        "image": "https://images.unsplash.com/photo-1544735716-392fe2489ffa?auto=format&fit=crop&w=1000&q=85",
        "emoji": "🌿"
    }
]


@app.route("/")
def home():
    return render_template(
        "index.html",
        destinations=destinations
    )


@app.route("/health")
def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
