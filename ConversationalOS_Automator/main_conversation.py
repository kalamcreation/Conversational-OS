from weather_agent import get_weather
from news_agent import get_news
from report_agent import generate_report

def main():
    print("🤖 Conversational Automation Module")
    print("Type 'exit' to quit.\n")
    print("You can say things like:")
    print("→ 'Show me today's weather'")
    print("→ 'Give me latest news'")
    print("→ 'Download daily report'\n")

    while True:
        user_input = input("🧑 You: ").lower()

        if user_input in ["exit", "quit", "bye"]:
            print("🤖 Bot: Goodbye! 👋")
            break

        elif "weather" in user_input:
            print("🤖 Bot:\n" + get_weather())

        elif "news" in user_input:
            print("🤖 Bot:\n" + get_news())

        elif "report" in user_input or "download" in user_input:
            print("🤖 Bot:\n" + generate_report())

        else:
            print("🤖 Bot: Sorry, I didn’t understand that. Try saying 'weather', 'news', or 'report'.")

if __name__ == "__main__":
    main()