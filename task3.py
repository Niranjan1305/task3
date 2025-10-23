import requests
from bs4 import BeautifulSoup


URL = "https://news.ycombinator.com/"
OUTPUT_FILE = "headlines.txt"
print(f"Attempting to fetch headlines from {URL}...")

try:
   
    headers = {
        'User-Agent': 'My Headline Scraper 1.0'
    }
    response = requests.get(URL, headers=headers)
    

    response.raise_for_status()

   
    soup = BeautifulSoup(response.text, 'html.parser')

    
    headline_elements = soup.select("span.titleline > a")

    if not headline_elements:
        print("No headlines found. The website structure may have changed.")
        exit()

    headlines = []
    for line in headline_elements:
        
        headlines.append(line.get_text().strip())

    print(f"Writing {len(headlines)} headlines to {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        for i, title in enumerate(headlines, 1):
            f.write(f"{i}. {title}\n")
            print(f"\nSuccess! Headlines saved to {OUTPUT_FILE}.")

except requests.exceptions.RequestException as e:
    print(f"Error: Could not fetch the URL. {e}")
except IOError as e:
    print(f"Error: Could not write to file. {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")