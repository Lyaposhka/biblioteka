from app import app


# Ожидаемый результат - 200 - код ответа сервера, означающий что запрос был успешно обработан
# Для получения искомого результата используются:
# 1 метод, создающий тестовый клиент
# 2 отправка get-запроса к корневому url-адресу
def test_index():
    assert app.test_client().get('/').status_code == 200


# Ожидаемый результат - /administration - url-адрес куда происходит временное перенаправление
# Для получения искомого результата используются:
# 1 метод, создающий тестовый клиент
# 2 отправка post-запроса к url-адресу \login с правильным логином и паролем
def test_login1():
    assert app.test_client().post(
        '/login',
        data={
            'login': 'admin',
            'password': 'admin'
        }
    ).headers['Location'] == '/administration'


# Ожидаемый результат - / - url-адрес куда происходит временное перенаправление
# Для получения искомого результата используются:
# 1 метод, создающий тестовый клиент
# 2 отправка post-запроса к url-адресу \login с неправильным логином и паролем
def test_login2():
    assert app.test_client().post(
        '/login',
        data={
            'login': ' ',
            'password': ' '
        }
    ).headers['Location'] == '/'


# Ожидаемый результат - отсутствие ключа 'logged_in' в текущей сессии пользователя
# Для получения искомого результата используются:
# 1 метод, создающий тестовый клиент
# 2 отправка get-запроса к url-адресу \logout
# 3 метод для чтения и изменения содержимого сессии
def test_logout():
    client = app.test_client()
    with client.session_transaction() as session:
        session['logged_in'] = True
    client.get('/logout')
    with client.session_transaction() as session:
        assert 'logged_in' not in session

