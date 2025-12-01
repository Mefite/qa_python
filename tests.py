from main import BooksCollector
import pytest

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_rating()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
    
    # Параметризованный тест на проверку допустимого количества символов в названии
    @pytest.mark.parametrize('name, approve', [
        ('A', True),  
        ('B' * 40, True), 
        ('', False),  
        ('C' * 41, False)  
    ])
    def test_add_new_book_title_length_limit(self, name, approve):
        collector = BooksCollector()
        collector.add_new_book(name)

        assert (name in collector.get_books_genre()) == approve

    # Нельзя установить недопустимый жанр
    def test_set_book_genre_set_invalid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Остров сокровищ')
        collector.set_book_genre('Остров сокровищ', 'Приключения')
        assert collector.get_book_genre('Остров сокровищ') == ''

    # У добавленной книги отсутсвует жанр
    def test_add_book_empty_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Остров сокровищ')
        assert collector.get_book_genre('Остров сокровищ') == ''

    # Можно вывести книги выбранного жанра
    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Остров сокровищ')
        collector.set_book_genre('Остров сокровищ', 'Мультфильмы')
        assert collector.get_books_with_specific_genre('Мультфильмы') == ['Остров сокровищ']

    # Можно вывести текущий словарь
    def test_get_books_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Остров сокровищ')
        assert collector.get_books_genre() == {'Остров сокровищ': ''}

    # Можно вывести список детских книг
    def test_get_books_for_children(self):
        collector = BooksCollector()
        collector.add_new_book('Остров сокровищ')
        collector.set_book_genre('Остров сокровищ', 'Мультфильмы')
        assert 'Остров сокровищ' in collector.get_books_for_children()

    #В списке детских книг отсутствуют жанры с возрастным рейтингом
    def test_get_books_for_children_except_adult(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        assert 'Оно' not in collector.get_books_for_children()

    #Можно добавить книгу в избранное
    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Остров сокровищ')
        collector.add_book_in_favorites('Остров сокровищ')
        assert 'Остров сокровищ' in collector.get_list_of_favorites_books()

     #Можно удалить книгу из избранного
    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Остров сокровищ')
        collector.add_book_in_favorites('Остров сокровищ')
        collector.delete_book_from_favorites('Остров сокровищ')
        assert 'Остров сокровищ' not in collector.get_list_of_favorites_books()

    #Можно вывести список избранных книг
    def test_get_list_of_favorites_books(self):
        collector = BooksCollector()
        collector.add_new_book('Остров сокровищ')
        collector.add_book_in_favorites('Остров сокровищ')
        assert collector.get_list_of_favorites_books() == ['Остров сокровищ']


    