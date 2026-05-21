# 📌 Boericke’s Homoeopathic Materia Medica Scraper

## 🧠 Project Overview

This project is a web scraper built to extract structured medical data from Boericke’s Homoeopathic Materia Medica website.

It collects all remedies (A–Z), parses each remedy page, and converts unstructured HTML content into a clean, machine-readable JSON dataset.

The final dataset can be used for:
- AI-powered clinical assistants
- search engines for remedies
- data analysis and research tools

---

## 🎯 Objective

To scrape and structure all remedies from:
👉 http://homeoint.org/books/boericmm/

and convert them into a structured JSON format containing:

- remedy name
- common name
- symptoms (by sections)
- general description
- relationships

---

## 🛠️ Tech Stack

- Python 3.9+
- requests (HTTP library)
- BeautifulSoup4 (HTML parsing)
- json (data formatting)

---

```md id="fix_final"
## 📁 Project Structure

```text
boericke-scraper/
├── scraper.py
├── requirements.txt
├── README.md
├── boericke_remedies.json
├── sample_output.json
├── failed_urls.txt
├── .gitignore
```
---

## ⚙️ Installation Steps

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd boericke-scraper
```

### 2. Create virtual environment
```bash
python -m venv venv
```

### 3. Activate virtual environment
- Windows
```bash
venv\Scripts\activate
```

- Mac/Linux
```bash
source venv/bin/activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### ▶️ How to Run
```bash
python scraper.py
```
---

## 📊 Output Format

The scraper generates a JSON array where each remedy is stored in a structured format like this:

```json
{
  "abbreviation": "ABIES-C",
  "full_name": "ABIES CANADENSIS-PINUS CANADENSIS",
  "common_name": "Hemlock Spruce",
  "source_url": "http://homeoint.org/books/boericmm/a/abies-c.htm",
  "letter": "A",
  "general": "General description text about the remedy...",
  "sections": {
    "Head": "Symptoms related to head...",
    "Stomach": "Symptoms related to digestion...",
    "Chest": "Symptoms related to respiration...",
    "Fever": "Fever-related symptoms...",
    "Dose": "Potency information..."
  }
}
```

---

## 📌 Features
- Scrapes all 26 alphabetical index pages (A–Z)
- Extracts individual remedy pages
- Parses structured medical sections (Head, Stomach, Fever, etc.)
- Cleans HTML noise and irrelevant text
- Handles missing or irregular data safely
- Saves results in structured JSON format
- Adds delay between requests for ethical scraping

---

## ⚠️ Error Handling
- Failed URLs are saved in failed_urls.txt
- Script continues execution even if some pages fail
- Network errors are handled using exception handling

---

## ⏱️ Performance Note
- Dataset contains ~1300+ remedies
- Scraping may take time due to large number of pages
- Delay is added between requests to avoid server overload

---

## 📤 Output Files

After running the scraper, the following files are generated:

- boericke_remedies.json → Final structured dataset
- sample_output.json → Sample output for testing
- failed_urls.txt → Logs failed URLs (if any)

---

## 🚀 Future Improvements
- Add database storage (MongoDB / PostgreSQL)
- Build REST API on top of dataset
- Add search functionality for remedies
- Apply NLP for symptom classification
- Deploy as web service

---

## 📌 Important Notes
- This project is for educational and research purposes only
- Scraping is done responsibly with delays between requests
- Data is extracted from publicly available sources

---
