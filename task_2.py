import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"  
response = requests.get(URL)  
soup = BeautifulSoup(response.text, "html.parser")  


headlines = []
for tag in soup.find_all(["h2", "title"]):  
    text = tag.get_text(strip=True)  
    if text and len(text) > 10:  
        headlines.append(text)

with open("headlines.txt", "w", encoding="utf-8") as file:
    for line in headlines:
        file.write(line + "\n")

print(f"{len(headlines)} headlines saved to headlines.txt")