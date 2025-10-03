import requests
import random
from bs4 import BeautifulSoup, Tag
from urllib.parse import urljoin
from io import BytesIO

def random_image():
    
    # PAGE = random.randint(1, 10)
    PAGE = 10
    BASE_URL = "https://binternet.revvy.de"
    CURRENT_URL = "https://binternet.revvy.de/search.php?q=cool+dogs"

    print(f"Fetching up to page {PAGE}...")

    current_url = CURRENT_URL
    image_links = []

    for page_num in range(1, PAGE + 1):
        print(f"Now on page {page_num}...")
        
        try:
            response = requests.get(current_url, timeout=10)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Failed to load page {page_num}: {e}")
            break

        soup = BeautifulSoup(response.text, 'html.parser')
        
        image_links.extend(soup.select('a.img-result'))
        
        next_tag = soup.find('a', string='Next page')
        if next_tag and isinstance(next_tag, Tag) and next_tag.get('href'):
            href_value = next_tag.get('href')
            if isinstance(href_value, str):  # Ensure it's a string
                current_url = urljoin(BASE_URL, href_value)
                # print(href_value)
            else:
                print(f"Invalid href attribute type on page {page_num}.")
                break
        else:
            print(f"No more pages after page {page_num}.")
            break

    print(f"Total image links found: {len(image_links)}")

    # download a random image from the collected links
    if image_links:
        random_link = random.choice(image_links)
        img_url = urljoin(BASE_URL, random_link.get('href'))
        print(f"Downloading image from: {img_url}")

        # try:
        #     img_response = requests.get(img_url, timeout=10)
        #     img_response.raise_for_status()
        #     with open(f"templates/{name}.jpg", "wb") as f:
        #         f.write(img_response.content)
        #     print(f"Image saved as {name}.jpg")
        # except requests.RequestException as e:
        #     print(f"Failed to download image: {e}")

        try:
            img_response = requests.get(img_url, timeout=10)
            img_response.raise_for_status()
            image_data = BytesIO(img_response.content)
            return image_data
        except requests.RequestException as e:
            print(f"Failed to download image: {e}")


if __name__ == "__main__":
    print(random_image())

