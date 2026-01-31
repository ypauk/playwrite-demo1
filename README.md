# Books to Scrape - Deep Crawler (Playwright)

A professional web scraping tool built with Python and Playwright for extracting detailed book data from a demo marketplace. This project demonstrates advanced scraping techniques like deep navigation, data cleaning, and modular architecture.

## 🚀 Features

- **Deep Navigation**: Goes beyond listing pages to visit each product's individual page for full details.
- **Robust Data Cleaning**: Uses Pydantic `field_validators` (mode='before') to clean currency symbols and availability text into clean `float` and `int` types.
- **Image URL Extraction**: Reconstructs absolute image paths from relative source attributes.
- **Pagination Support**: Automatically navigates through multiple pages of the catalog.
- **Modular Architecture**: Separates logic into Models (Data), Scraper (Logic), and Main (Entry point).
- **Pro Logging**: Uses `loguru` for beautiful, informative console output and error tracking.

## 🛠️ Tech Stack

- **Python 3.10+**
- **Playwright**: For browser automation and handling dynamic content.
- **Pydantic v2**: For data validation and transformation.
- **Loguru**: For professional logging.

## 📦 Installation

1. **Clone the repository**:
   ```bash
   git clone [https://github.com/yourusername/books-crawler.git](https://github.com/yourusername/books-crawler.git)
   cd books-crawler
Set up a virtual environment:

Bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
Install dependencies:

Bash
pip install -r requirements.txt
Install Playwright Browsers:

Bash
playwright install chromium
🚦 Usage
To start the scraper, simply run:

Bash
python main.py
You can configure the number of pages to scrape in main.py:

Python
scraper.run(max_pages=3)
📊 Output
The data is saved to data/books_results.csv with the following fields:

title: Full title of the book.

price: Clean numeric price (float).

availability: Stock count as an integer.

url: Direct link to the product.

image_url: Direct link to the high-res cover image.

📝 License
MIT License. Feel free to use this project for learning or commercial purposes.