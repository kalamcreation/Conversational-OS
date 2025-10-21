import requests

def get_news():
    api_key = "pub_e29ce52268654a02a053407cb4c92be3"  # Replace with your real key
    url = f"https://newsdata.io/api/1/news?apikey={api_key}&country=us&language=en&category=technology"

    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        articles = data.get("results", [])
        if not articles:
            return "⚠️ No news articles found at this moment."

        news_list = "🗞️ Latest News:\n\n"
        for i, article in enumerate(articles[:5], 1):  # show top 5
            news_list += f"{i}. {article['title']}\n"
            news_list += f"   🔗 {article['link']}\n\n"
        return news_list
    else:
        return f"❌ Failed to fetch news. Status code: {response.status_code}"
