# Код для изучения библиотеки requests
import requests

print("=== ИЗУЧАЕМ БИБЛИОТЕКУ REQUESTS ===")
print()

# URL сайта, с которого будем получать данные
url = "https://example.com"

try:
    #отправляем запрос на получение данных
    print("1. Отправляем GET-запрос на сайт...")
    response = requests.get(url)
    
    #проверяем статус ответа сервера
    print(f"2. Статус ответа сервера: {response.status_code}")
    print(f"3. Фактический URL: {response.url}")
    
    # ШАГ 3: РАБОТАЕМ С ДАННЫМИ ОТВЕТА
    print()
    print("4. Анализируем полученные данные:")
    print(f"   - response.text: {response.text[:50]}...") #покажем первые 80 символов
    print(f"   - response.content: {response.content[:50]}...") #покажем первые 50 байт
    print(f"   - response.ok: {response.ok}")
    
    #сохраним наши данные в двух файликах, в одном инфо. о сайте, в другом - текст с сайта
    print()
    print("5. Сохраняем данные в файлы...")
    
    # Сохраняем полный HTML-код страницы
    with open('website_text.txt', 'w', encoding='utf-8') as f:
        f.write("=== ПОЛНЫЙ HTML-КОД СТРАНИЦЫ ===\n")
        f.write(response.text)
    
    # Сохраняем техническую информацию о запросе
    with open('website_info.txt', 'w', encoding='utf-8') as f:
        f.write("=== ТЕХНИЧЕСКАЯ ИНФОРМАЦИЯ О ЗАПРОСЕ ===\n")
        f.write(f"URL сайта: {response.url}\n")
        f.write(f"Код статуса: {response.status_code}\n")
        f.write(f"Запрос успешен: {response.ok}\n")
        f.write(f"Размер страницы: {len(response.text)} символов\n")
    
    print("6. Файлы успешно созданы:")
    print("   - website_text.txt (полный HTML-код сайта)")
    print("   - website_info.txt (информация о запросе)")
    
    # ШАГ 5: ПОКАЗЫВАЕМ РАЗНИЦУ МЕЖДУ TEXT И CONTENT
    print()
    print("7. Важное отличие: text vs content")
    print(f"   Тип response.text: {type(response.text)}")
    print(f"   Тип response.content: {type(response.content)}")
    print(f"   Длина text (символов): {len(response.text)}")
    print(f"   Длина content (байт): {len(response.content)}")
    
except requests.exceptions.ConnectionError:
    print("Ошибка подключения: проверьте интернет-соединение")
except requests.exceptions.Timeout:
    print("Таймаут: сервер не ответил вовремя")
except requests.exceptions.RequestException as e:
    print(f"Ошибка при выполнении запроса: {e}")

print()
print("=" * 50)
print("Вот тут мы пока и остановимся)")
print("=" * 50)