import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://quotes.toscrape.com/"

# Send request to website
response = requests.get(url)

# Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Lists to store data
quotes = []
authors = []

# Extract quotes and authors
for quote in soup.find_all("div", class_="quote"):
    text = quote.find("span", class_="text").text
    author = quote.find("small", class_="author").text
    
    quotes.append(text)
    authors.append(author)

# Create DataFrame
data = pd.DataFrame({
    "Quote": quotes,
    "Author": authors
})

# Save to CSV file
data.to_csv("quotes_data.csv", index=False)

print("Web Scraping completed successfully!")
print(data.head())
