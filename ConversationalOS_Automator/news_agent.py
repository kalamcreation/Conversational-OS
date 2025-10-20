import requests

def get_news():
    url = "https://gnews.io/api/v4/top-headlines"
    params = {
        "token": "demo",   # Replace with your GNews token if you have one
        "lang": "en",
        "country": "us",
        "max": 3
    }

    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()
        articles = data.get("articles", [])
        news_list = "🗞️ Top Headlines:\n\n"
        for i, article in enumerate(articles, 1):
            news_list += f"{i}. {article['title']}\n   🔗 {article['url']}\n\n"
        return news_list
    else:
        return "❌ Failed to fetch news."
