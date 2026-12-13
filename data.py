"""Данные приложения и функции для работы с ними."""

books = [
    # --- ПРОЗА И ПЬЕСЫ ---
    {
        "id": 1,
        "title": "Преступление и наказание",
        "author": "Фёдор Достоевский",
        "year": 1866,
        "genre": "Роман",
        "description": "История бывшего студента Раскольникова, решившегося на страшное преступление.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Преступление_и_наказание_(Достоевский)",
        "reviews": [{"author": "Аня", "text": "Тяжело, но мощно. Петербург как живой персонаж.", "rating": 10}],
    },
    {
        "id": 2,
        "title": "Война и мир",
        "author": "Лев Толстой",
        "year": 1869,
        "genre": "Роман-эпопея",
        "description": "Судьбы нескольких семей на фоне Отечественной войны 1812 года.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Война_и_мир_(Толстой)",
        "reviews": [],
    },
    {
        "id": 3,
        "title": "Мастер и Маргарита",
        "author": "Михаил Булгаков",
        "year": 1967,
        "genre": "Роман",
        "description": "Дьявол приезжает в Москву 1930-х, а параллельно рассказывается история Понтия Пилата.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Мастер_и_Маргарита_(Булгаков)",
        "reviews": [{"author": "Игорь", "text": "Кот Бегемот — лучший персонаж.", "rating": 10}],
    },
    {
        "id": 4,
        "title": "Евгений Онегин",
        "author": "Александр Пушкин",
        "year": 1833,
        "genre": "Роман в стихах",
        "description": "Классическая история о неразделённой любви и упущенных возможностях.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Евгений_Онегин_(Пушкин)",
        "reviews": [],
    },
    {
        "id": 5,
        "title": "Вишнёвый сад",
        "author": "Антон Чехов",
        "year": 1904,
        "genre": "Пьеса",
        "description": "Утончённая пьеса о смене эпох и утрате дворянских гнёзд.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Вишнёвый_сад_(Чехов)",
        "reviews": [],
    },
    {
        "id": 6,
        "title": "Господин из Сан-Франциско",
        "author": "Иван Бунин",
        "year": 1915,
        "genre": "Рассказ",
        "description": "Философский рассказ о быстротечности жизни.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Господин_из_Сан-Франциско_(Бунин)",
        "reviews": [],
    },
    {
        "id": 7,
        "title": "Дубровский",
        "author": "Александр Пушкин",
        "year": 1841,
        "genre": "Роман",
        "description": "История благородного разбойника Владимира Дубровского.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Дубровский_(Пушкин)",
        "reviews": [],
    },
    {
        "id": 8,
        "title": "Идиот",
        "author": "Фёдор Достоевский",
        "year": 1869,
        "genre": "Роман",
        "description": "Князь Мышкин возвращается в Россию и сталкивается с жестокостью мира.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Идиот_(Достоевский)",
        "reviews": [],
    },
    {
        "id": 9,
        "title": "Братья Карамазовы",
        "author": "Фёдор Достоевский",
        "year": 1880,
        "genre": "Роман",
        "description": "История отцеубийства и духовных исканий.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Братья_Карамазовы_(Достоевский)",
        "reviews": [],
    },
    {
        "id": 10,
        "title": "Анна Каренина",
        "author": "Лев Толстой",
        "year": 1877,
        "genre": "Роман",
        "description": "Трагическая история любви замужней женщины.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Анна_Каренина_(Толстой)",
        "reviews": [],
    },
    {
        "id": 11,
        "title": "Собачье сердце",
        "author": "Михаил Булгаков",
        "year": 1925,
        "genre": "Повесть",
        "description": "Профессор Преображенский превращает собаку в человека.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Собачье_сердце_(Булгаков)",
        "reviews": [],
    },
    {
        "id": 12,
        "title": "Герой нашего времени",
        "author": "Михаил Лермонтов",
        "year": 1840,
        "genre": "Роман",
        "description": "Психологический портрет Печорина, человека лишнего поколения.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Герой_нашего_времени_(Лермонтов)",
        "reviews": [],
    },
    {
        "id": 13,
        "title": "Мёртвые души",
        "author": "Николай Гоголь",
        "year": 1842,
        "genre": "Поэма",
        "description": "Чичиков скупает души умерших крестьян.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Мёртвые_души_(Гоголь)",
        "reviews": [],
    },
    {
        "id": 14,
        "title": "Отцы и дети",
        "author": "Иван Тургенев",
        "year": 1862,
        "genre": "Роман",
        "description": "Конфликт поколений и нигилизм Базарова.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Отцы_и_дети_(Тургенев)",
        "reviews": [],
    },
    {
        "id": 15,
        "title": "Обломов",
        "author": "Иван Гончаров",
        "year": 1859,
        "genre": "Роман",
        "description": "История лежащего на диване Ильи Ильича Обломова.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Обломов_(Гончаров)",
        "reviews": [],
    },
    {
        "id": 16,
        "title": "Гроза",
        "author": "Александр Островский",
        "year": 1859,
        "genre": "Пьеса",
        "description": "Трагедия Катерины в купеческом городе Калинове.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Гроза_(Островский)",
        "reviews": [],
    },
    {
        "id": 17,
        "title": "Калина красная",
        "author": "Василий Шукшин",
        "year": 1973,
        "genre": "Повесть",
        "description": "История бывшего вора, пытающегося начать честную жизнь.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Калина_красная_(Шукшин)",
        "reviews": [],
    },
    {
        "id": 18,
        "title": "Generation «П»",
        "author": "Виктор Пелевин",
        "year": 1999,
        "genre": "Роман",
        "description": "Сатира на постсоветскую рекламу и массовую культуру.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Generation_«П»_(Пелевин)",
        "reviews": [],
    },
    {
        "id": 19,
        "title": "Двенадцать стульев",
        "author": "Ильф и Петров",
        "year": 1928,
        "genre": "Роман",
        "description": "Остап Бендер ищет бриллианты в стульях гарнитура мадам Петуховой.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Двенадцать_стульев_(Ильф_и_Петров)",
        "reviews": [],
    },
    
    # --- СТИХИ И ПОЭМЫ ---
    {
        "id": 20,
        "title": "Я помню чудное мгновенье",
        "author": "Александр Пушкин",
        "year": 1825,
        "genre": "Стихи",
        "description": "Знаменитое стихотворение, посвящённое Анне Керн.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/К_***_(Я_помню_чудное_мгновенье)",
        "reviews": [],
    },
    {
        "id": 21,
        "title": "Парус",
        "author": "Михаил Лермонтов",
        "year": 1832,
        "genre": "Стихи",
        "description": "Одинокий парус как символ мятежной души.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Парус_(Лермонтов)",
        "reviews": [],
    },
    {
        "id": 22,
        "title": "Облако в штанах",
        "author": "Владимир Маяковский",
        "year": 1915,
        "genre": "Поэма",
        "description": "Бунтарская поэма раннего Маяковского.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Облако_в_штанах_(Маяковский)",
        "reviews": [],
    },
    {
        "id": 23,
        "title": "Реквием",
        "author": "Анна Ахматова",
        "year": 1963,
        "genre": "Поэма",
        "description": "Трагическое произведение о годах репрессий.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Реквием_(Ахматова)",
        "reviews": [],
    },
    {
        "id": 24,
        "title": "Мне нравится, что вы больны не мной",
        "author": "Марина Цветаева",
        "year": 1915,
        "genre": "Стихи",
        "description": "Ироничное и нежное стихотворение о любви.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Мне_нравится,_что_вы_больны_не_мной_(Цветаева)",
        "reviews": [],
    },
    {
        "id": 25,
        "title": "Берёза",
        "author": "Сергей Есенин",
        "year": 1913,
        "genre": "Стихи",
        "description": "Классический пейзаж русской деревни.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Берёза_(Есенин)",
        "reviews": [],
    },
    {
        "id": 26,
        "title": "Письма римскому другу",
        "author": "Иосиф Бродский",
        "year": 1972,
        "genre": "Стихи",
        "description": "Философские размышления в форме античных писем.",
        "content": "Читать онлайн: https://ru.wikisource.org/wiki/Письма_римскому_другу_(Бродский)",
        "reviews": [],
    },
]

_next_id = [max((b["id"] for b in books), default=0) + 1]


def get_all_books():
    return books

def get_book(book_id):
    return next((b for b in books if b["id"] == book_id), None)

def add_book(title, author, year, genre, description, content):
    new_book = {
        "id": _next_id[0], "title": title, "author": author,
        "year": year, "genre": genre, "description": description,
        "content": content, "reviews": [],
    }
    books.append(new_book)
    _next_id[0] += 1
    return new_book

def update_book(book_id, **fields):
    book = get_book(book_id)
    if book:
        for key, value in fields.items():
            book[key] = value
    return book

def delete_book(book_id):
    book = get_book(book_id)
    if book:
        books.remove(book)
    return book

def add_review(book_id, author, text, rating):
    book = get_book(book_id)
    if book:
        book["reviews"].append({"author": author, "text": text, "rating": rating})

def delete_review(book_id, index):
    book = get_book(book_id)
    if book and 0 <= index < len(book["reviews"]):
        book["reviews"].pop(index)

def get_recommendations(book, limit=3):
    return [b for b in books if b["id"] != book["id"] and (b["genre"] == book["genre"] or b["author"] == book["author"])][:limit]

def get_random_books(limit=3):
    import random
    return random.sample(books, min(limit, len(books))) if books else []

# --- НОВЫЕ ФУНКЦИИ ДЛЯ АВТОРОВ И СТИХОВ ---
def get_all_authors():
    """Возвращает список уникальных авторов в алфавитном порядке."""
    return sorted(list(set(b["author"] for b in books)))

def get_books_by_author(author_name):
    """Возвращает все книги автора, отсортированные по году."""
    author_books = [b for b in books if b["author"] == author_name]
    return sorted(author_books, key=lambda x: x["year"])

def get_all_poems():
    """Возвращает только стихи и поэмы."""
    return [b for b in books if b["genre"] in ["Стихи", "Поэма"]]