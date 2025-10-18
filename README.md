# Telegram Group Analyzer

Это проект на Python.  
Он подключается к Telegram и смотрит, что происходило в группе за последние 7 дней кто писал, сколько сообщений и какие темы были активные.  
В конце делает JSON файл.

## Как запустить

1. Установи зависимости:
   ```bash
   pip install -r requirements.txt
   ```

2. Укажи свои данные из [my.telegram.org](https://my.telegram.org):
   ```python
   API_ID = your_api_id
   API_HASH = "your_api_hash"
   ```

3. Запусти скрипт:
   ```bash
   python app.py
   ```

   При первом запуске Telegram попросит ввести номер телефона и код подтверждения.  
   После этого создастся файл `session.session`, где будет храниться токен входа.


## Что делает скрипт

- Сканирует выбранную Telegram-группу например: `https://t.me/Python`
- Собирает сообщения за последние 7 дней  
- Группирует их по датам и темам 
- Сохраняет результат в `report.json` в таком виде:

   ```json
   {
     "timezone": "Asia/Tashkent",
     "days": [
       {
         "date": "2025-10-10",
         "threads": [
           {"topic": "General", "messages": 15, "users": 9}
         ]
       }
     ]
   }
   ```



## Замечания

- Работает через Telethon, при первом запуске нужно ввести номер и код из Telegram.  
- Файл `session.session` — это твой вход, никому не отправляй.  
- Если хочешь войти заново — просто удали этот файл.

---

## Зависимости

Указаны в `requirements.txt`:
```
telethon
pytz
```



