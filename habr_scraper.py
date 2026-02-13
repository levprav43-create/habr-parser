import requests
from bs4 import BeautifulSoup

# 🔑 Ключевые слова
KEYWORDS = ['питон', 'веб', 'разработка', 'ai']

# 🌐 Заголовки
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36',
    'Accept-Language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7',
}

# 📰 URL
URL = 'https://habr.com/ru/articles/'

try:
    response = requests.get(URL, headers=HEADERS, timeout=10)
    response.raise_for_status()
except requests.exceptions.RequestException as e:
    print(f"❌ Ошибка запроса: {e}")
    exit(1)

soup = BeautifulSoup(response.text, 'lxml')

# 🔍 Ищем статьи (актуальный класс на февраль 2026)
articles = soup.find_all('article', class_='tm-articles-list__item')

if not articles:
    print("⚠️ Не найдено ни одной статьи. Возможно, изменилась структура сайта.")
    exit(0)

found_count = 0
for article in articles:
    # 🕒 Дата
    time_tag = article.find('time')
    date_str = time_tag.get_text(strip=True) if time_tag else "Неизвестно"

    # 📝 Заголовок
    title_tag = article.find('h2', class_='tm-title')
    if not title_tag:
        continue
    title = title_tag.get_text(strip=True)

    # 🔗 Ссылка
    link_tag = title_tag.find('a')
    if not link_tag:
        continue
    href = link_tag.get('href')
    if not href or not isinstance(href, str):
        continue
    full_link = 'https://habr.com' + href

    # 📖 Превью
    preview_tag = article.find('div', class_='tm-article-snippet')
    preview_text = preview_tag.get_text(strip=True) if preview_tag else ''

    # 🔍 Поиск по ключевым словам
    text_to_search = (title + ' ' + preview_text).lower()
    if any(word in text_to_search for word in KEYWORDS):
        print(f"{date_str} – {title} – {full_link}")
        found_count += 1

# ✅ Итог: если нашли хотя бы одну статью — не показываем "ничего не найдено"
if found_count == 0:
    print("\n🔍 Ничего не найдено по ключевым словам:", KEYWORDS)
    print("💡 Совет: попробуйте добавить 'питон', 'разработка', 'ai', 'javascript'")
else:
    print(f"\n✅ Найдено {found_count} статей по вашим ключевым словам.")