import unittest
import urllib.parse
import re
from app import app
import data

class TestLibrary(unittest.TestCase):

    def setUp(self):
        # Настраиваем Flask для тестирования
        app.config['TESTING'] = True
        self.client = app.test_client()

    def test_links_are_correct(self):
        """Проверяем, что ссылка ведет именно на ту книгу, чье название указано."""
        print("\n--- Проверка ссылок ---")
        for book in data.books:
            # Ищем ссылку в тексте (поле content)
            urls = re.findall(r'https?://[^\s]+', book['content'])
            self.assertTrue(urls, f"У книги '{book['title']}' нет ссылки!")
            
            # Декодируем URL (чтобы русские буквы читались)
            url = urllib.parse.unquote(urls[0])
            
            # В Викитеке название книги всегда есть в URL.
            expected_title = book['title'].replace(' ', '_')
            
            # ВЫВОДИМ В ТЕРМИНАЛ, ЧТО ИМЕННО ПРОВЕРЯЕМ
            print(f"📖 {book['title']}: ищем '{expected_title}' в ссылке...")
            print(f"   Ссылка: {url}")
            
            # Проверяем, что название книги есть внутри ссылки
            self.assertIn(
                expected_title, 
                url, 
                f"Ссылка для '{book['title']}' ведет не туда: {url}"
            )
            print("   ✅ Ссылка верная!")

    def test_search_by_title(self):
        """Проверяем поиск по названию."""
        print("\n--- Проверка поиска по названию (Война) ---")
        response = self.client.get('/?search=Война')
        self.assertEqual(response.status_code, 200)
        self.assertIn('<h3>Война и мир</h3>'.encode('utf-8'), response.data)
        self.assertNotIn('<h3>Мастер и Маргарита</h3>'.encode('utf-8'), response.data)
        print("✅ Поиск по названию работает: нашлась только 'Война и мир'")

    def test_search_by_author(self):
        """Проверяем поиск по автору."""
        print("\n--- Проверка поиска по автору (Пушкин) ---")
        response = self.client.get('/?search=Пушкин')
        self.assertEqual(response.status_code, 200)
        self.assertIn('<h3>Евгений Онегин</h3>'.encode('utf-8'), response.data)
        self.assertIn('<h3>Дубровский</h3>'.encode('utf-8'), response.data)
        self.assertNotIn('<h3>Война и мир</h3>'.encode('utf-8'), response.data)
        print("✅ Поиск по автору работает: нашлись книги Пушкина, Толстой не попал.")

    def test_search_empty_returns_all(self):
        """Проверяем, что пустой поиск показывает все книги."""
        print("\n--- Проверка пустого поиска ---")
        response = self.client.get('/?search=')
        self.assertEqual(response.status_code, 200)
        for book in data.books:
            self.assertIn(book['title'].encode('utf-8'), response.data)
        print("✅ Пустой поиск показывает все книги.")

    def test_search_new_author(self):
        """Проверяем поиск по добавленному автору (Маяковский)."""
        print("\n--- Проверка поиска по автору (Маяковский) ---")
        response = self.client.get('/?search=Маяковский')
        self.assertEqual(response.status_code, 200)
        self.assertIn('<h3>Облако в штанах</h3>'.encode('utf-8'), response.data)
        print("✅ Поиск нашел стихи Маяковского.")


if __name__ == '__main__':
    unittest.main(verbosity=2)