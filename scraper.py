import re
import json
import time
import requests

from bs4 import BeautifulSoup
from urllib.parse import urljoin


BASE_URL = "http://homeoint.org/books/boericmm/"


def clean_text(text: str) -> str:

    return re.sub(r"\s+", " ", text).strip()


def fetch_letter_index(letter: str) -> list:

    url = urljoin(BASE_URL, f"{letter.lower()}.htm")

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    remedy_links = []

    for link in soup.find_all("a"):

        href = link.get("href")

        if (
            href
            and href.endswith(".htm")
            and f"{letter.lower()}/" in href
     ):

            abbreviation = link.get_text(strip=True)

            remedy_url = urljoin(BASE_URL, href)

            remedy_links.append({
                "abbreviation": abbreviation,
                "url": remedy_url
            })

    return remedy_links


def scrape_remedy_page(remedy: dict, letter: str) -> dict:

    url = remedy["url"]

    abbreviation = remedy["abbreviation"].upper()

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    text = soup.get_text(separator=" ", strip=True)

    text = clean_text(text)

    # -----------------------------
    # Extract headings
    # -----------------------------

    headings = []

    for tag in soup.find_all("b"):

        heading = tag.get_text(strip=True)

        if heading.endswith(".--"):

            headings.append(heading)

    # -----------------------------
    # Extract sections
    # -----------------------------

    sections = {}

    for i in range(len(headings)):

        current_heading = headings[i]

        clean_heading = current_heading.replace(".--", "").strip()

        start = text.find(current_heading)

        if i + 1 < len(headings):

            next_heading = headings[i + 1]

            end = text.find(next_heading)

            section_text = text[start + len(current_heading):end]

        else:

            section_text = text[start + len(current_heading):]

        section_text = section_text.replace("Copyright © Médi-T 1999 Home", "")

        section_text = section_text.replace("Copyright © Médi-T 1999", "")

        section_text = section_text.replace("Home", "")

        sections[clean_heading] = clean_text(section_text)

    # -----------------------------
    # Extract full name/common name
    # -----------------------------

    paragraphs = soup.find_all("p")

    full_name = None

    common_name = None

    for p in paragraphs:

        p_text = p.get_text("\n", strip=True)

        lines = []

        for line in p_text.split("\n"):

            clean_line = line.strip()

            if clean_line:

                lines.append(clean_line)

        for i, line in enumerate(lines):

            if line.isupper() and abbreviation.split("-")[0].upper() in line:

                full_name = line

                if i + 1 < len(lines):

                    common_name = lines[i + 1]

                break

        if full_name:

            break

    # -----------------------------
    # Extract general section
    # -----------------------------

    general = ""

    if headings and full_name and common_name:

        first_heading = headings[0]

        start = text.find(common_name)

        end = text.find(first_heading)

        if start != -1 and end != -1:

            general = text[start:end]
    return {
        "abbreviation": abbreviation,
        "full_name": full_name,
        "common_name": common_name,
        "source_url": url,
        "letter": letter.upper(),
        "general": clean_text(general),
        "sections": sections
    }


def save_output(data: list):

    with open("boericke_remedies.json", "w", encoding="utf-8") as file:

        json.dump(data, file, indent=2, ensure_ascii=False)

def load_existing_data() -> list:

    try:

        with open("boericke_remedies.json", "r", encoding="utf-8") as file:

            return json.load(file)

    except FileNotFoundError:

        return []


def main():

    all_remedies = load_existing_data()

    scraped_urls = set()

    for item in all_remedies:

       scraped_urls.add(item["source_url"])
 
    for letter in "abcdefghijklmnopqrstuvwxyz":

       remedy_links = fetch_letter_index(letter)

       print(f"\n[{letter.upper()}] Found {len(remedy_links)} remedies")

       for index, remedy in enumerate(remedy_links, start=1):

    

    

    
        if remedy["url"] in scraped_urls:

            print(f"Skipping already scraped: {remedy['abbreviation']}")

            continue

        try:

            print(f"[{letter.upper()}] Scraping {index}/{len(remedy_links)} - {remedy['abbreviation']}")

            data = scrape_remedy_page(remedy, letter)

            all_remedies.append(data)

            time.sleep(1)

        except Exception as e:

            failed_url = remedy["url"]

            print("Failed:", failed_url)

            print(e)

            with open("failed_urls.txt", "a", encoding="utf-8") as file:

                file.write(failed_url + "\n")
            

           

    save_output(all_remedies)

    print(f"\nTotal remedies scraped: {len(all_remedies)}")

    print("\nSaved sample_output.json")


if __name__ == "__main__":

    main()