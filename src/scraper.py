import csv
from playwright.sync_api import sync_playwright
from loguru import logger
from .models import Book  # Импортируем модель из соседнего файла


class BookScraper:
    def __init__(self, base_url="https://books.toscrape.com/"):
        self.base_url = base_url
        self.results = []

    def _get_full_url(self, path: str) -> str:
        """Вспомогательный метод для очистки ссылок"""
        clean_path = path.replace("../", "").replace("catalogue/", "")
        return f"{self.base_url}catalogue/{clean_path}"

    def scrape_book_details(self, page, url: str):
        """Метод для сбора данных внутри одной книги"""
        page.goto(url)

        # Собираем данные из HTML
        title = page.query_selector("h1").inner_text()
        price = page.query_selector(".price_color").inner_text()
        stock = page.query_selector(".instock.availability").inner_text()

        # Работа с изображением
        img_el = page.query_selector(".item.active img")
        raw_img_url = img_el.get_attribute("src")
        clean_img_url = self.base_url + raw_img_url.replace("../../", "")

        # Создаем объект модели (тут сработает наш 'mode=before')
        return Book(
            title=title,
            price=price,
            availability=stock,
            url=url,
            image_url=clean_img_url
        )

    def run(self, max_pages: int = 1):
        """Основной цикл управления браузером"""
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()

            page.goto(self.base_url)
            current_page = 1

            while current_page <= max_pages:
                logger.info(f"--- Парсинг страницы {current_page} ---")

                # Собираем ссылки на книги
                links = page.query_selector_all("h3 a")
                urls = [self._get_full_url(l.get_attribute("href")) for l in links]

                for url in urls:
                    try:
                        book_data = self.scrape_book_details(page, url)
                        self.results.append(book_data)
                        logger.info(f"Собрано: {book_data.title}")
                    except Exception as e:
                        logger.error(f"Ошибка на {url}: {e}")

                # Переход на следующую страницу
                next_btn = page.query_selector(".next a")
                if next_btn and current_page < max_pages:
                    next_path = next_btn.get_attribute("href")
                    # Корректируем URL для перехода
                    target_url = self.base_url if "catalogue" in next_path else self.base_url + "catalogue/"
                    page.goto(target_url + next_path)
                    current_page += 1
                else:
                    break

            browser.close()
            self.save_data()

    def save_data(self, filename="data/books_results.csv"):
        """Сохранение списка объектов в CSV"""
        if not self.results:
            return

        import os
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        with open(filename, "w", newline="", encoding="utf-8") as f:
            # model_dump() превращает объекты Pydantic в обычные словари
            writer = csv.DictWriter(f, fieldnames=self.results[0].model_dump().keys())
            writer.writeheader()
            writer.writerows([b.model_dump() for b in self.results])

        logger.success(f"Файл сохранен: {filename}")