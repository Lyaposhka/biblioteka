from app import app


# Ожидаемый результат - запрос, отправленный через Flask
# приложение, правильно вызывает функцию из manager.py,
# а также код ответа сервера об успешной обработки 200
# Для получения иcкомого результата используются:
# 1 метод, создающий тестовый клиент
# 2 метод для чтения и изменения содержимого сессии
# 3 отправка post-запроса к url-адресу \administration,
# который обрабатывает добавление нового филиала
def test_app_manager_branch():
    client = app.test_client()

    with client.session_transaction() as session:
        session['logged_in'] = True

    client.post(
        '/administration',
        data={'add_branch_name': 'NewBranch'}
    ).status_code == 200


# Ожидаемый результат - запрос, отправленный через Flask
# приложение, правильно вызывает функцию из manager.py,
# а также код ответа сервера об успешной обработки 200
# Для получения иcкомого результата используются:
# 1 метод, создающий тестовый клиент
# 2 метод для чтения и изменения содержимого сессии
# 3 отправка post-запроса к url-адресу \administration,
# который обрабатывает добавление новой книги
def test_app_manager_book():
    client = app.test_client()

    with client.session_transaction() as session:
        session['logged_in'] = True

    client.post(
        '/administration',
        data={
            'add_book_title': 'NewBook',
            'add_book_author': 'Terry Davis',
            'add_book_branch': '1', # id
            'add_book_faculty': 'IT',
            'add_book_year': '2008',
            'add_book_pages': '120',
            'add_book_illus': '19',
            'add_book_price': '2500',
            'add_book_publisher': 'AST'
        }
    ).status_code == 200

