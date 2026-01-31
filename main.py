from src.scraper import BookScraper
from loguru import logger


def main():
    logger.info("Процес збору даних розпочато...")

    scraper = BookScraper()
    # Можеш додати налаштування, скільки сторінок парсити
    scraper.run(max_pages=3)

    logger.success("Проект завершено. Перевір папку data/")


if __name__ == "__main__":
    main()