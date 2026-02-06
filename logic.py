import requests
import time
from bs4 import BeautifulSoup

def fetch_telegram_news(batches=2, initial_news_count=10, delay=3):
    """
    Генератор, который возвращает отформатированные строки для Telegram
    Каждый yield возвращает ОДНУ новость как строку
    """
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Content-Type": "application/json"
    }
    
    query_news = """
    query InfiniteList($projectId: String!, $lang: String = "ru", $url: String, $take: Int, $skip: Int)  {
        contents(
        project_id: $projectId
        lang: $lang
        url: $url
        take: $take
        skip: $skip
        ) {
            title {
                long
            }   
            description {
                long
            }
        }
    }
    """
    
    new_news = initial_news_count
    cycle = 0
    
    for batch_num in range(1, batches + 1):
        time.sleep(delay)
        
        playload_news = {
            "operationName": "InfiniteList",
            "query": query_news,
            "variables": {
                "projectId": "5107de83-f208-4ca4-87ed-9b69d58d16e1",
                "lang": "ru",
                "url": "/",
                "take": new_news,
                "skip": cycle
            }
        }
        
        response = requests.post(
            "https://point.md/graphql",
            headers=headers,
            json=playload_news
        ).json()
        
        # Обрабатываем каждую новость отдельно
        if 'data' in response and 'contents' in response['data']:
            for item_num, item in enumerate(response['data']['contents'], 1):
                title = item.get('title', {}).get('long', 'Без заголовка')
                description = item.get('description', {}).get('long', '')
                
                # Очищаем HTML из описания
                if description:
                    soup = BeautifulSoup(description, 'html.parser')
                    clean_description = soup.get_text()
                else:
                    clean_description = ""
                
                # Форматируем как строку (а не список!)
                formatted_text = f"📰 <b>{title}</b>\n\n{clean_description}"
                
                # Обрезаем если слишком длинное для Telegram
                if len(formatted_text) > 4000:
                    formatted_text = formatted_text[:3997] + "..."
                
                yield formatted_text  # Возвращаем СТРОКУ
        
        cycle += 1
        new_news += 10


# Пример использования
def send_to_telegram_bot():
    """
    Пример функции для отправки в Telegram бота
    """
    # Импортируем библиотеку для работы с Telegram
    # from telegram import Bot
    # from telegram.error import TelegramError
    
    # bot = Bot(token="YOUR_BOT_TOKEN")
    # chat_id = "YOUR_CHAT_ID"
    
    news_counter = 0
    for news_text in fetch_telegram_news(batches=2, initial_news_count=5):
        try:
            # Проверяем, что это строка (а не список)
            if isinstance(news_text, str):
                print(f"Отправляем новость #{news_counter + 1}:")
                print(f"Тип данных: {type(news_text)}")
                print(f"Длина текста: {len(news_text)} символов")
                print(f"Первые 100 символов: {news_text[:100]}...")
                print("-" * 50)
                
                # Реальная отправка в Telegram (раскомментировать):
                # bot.send_message(
                #     chat_id=chat_id,
                #     text=news_text,
                #     parse_mode='HTML'
                # )
                
                news_counter += 1
            else:
                print(f"Ошибка: получен не строковый тип данных: {type(news_text)}")
                
        except Exception as e:
            print(f"Ошибка при отправке: {e}")
    
    print(f"\nВсего отправлено новостей: {news_counter}")

def clean_text(text: str) -> str:
    return " ".join(text.split())  # убирает \n, лишние пробелы, табы
# Тестируем
if __name__ == "__main__":
    send_to_telegram_bot()