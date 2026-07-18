import requests
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv("SPORTS_API")
def main():
    url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={api_key}"
    respond=requests.get(url)
    data=respond.json()
    while True:
        for article in data["articles"]:
            print("Title:", article["title"])
            print("Source:", article["source"]["name"])
            print("Author:", article["author"])
            print("Published:", article["publishedAt"])
            print("URL:", article["url"])
            print("_" * 25)
        break
   
if __name__=="__main__":
    main()