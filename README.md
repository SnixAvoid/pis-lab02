# ПИС — ЛР №2

Джума Даниэль Анасович, БСТ2355.


На / — шаблон с CSS, на /index/ — версия без CSS. На /hello/ и /hello/plain/
одинаковая строка с разным Content-Type. Встроенное приложение flatpages
доступно через админку. Плоские страницы, привязанные к сайту, открываются через /flatpages/.

## Как запустить

Python 3.12 и Django 5.2. Создайте окружение: `python -m venv .venv`.
Активируйте его с помощью `.venv\Scripts\activate.bat` в cmd,
`.venv\Scripts\Activate.ps1` в PowerShell или `source .venv/bin/activate` в Linux.

```text
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Откройте http://127.0.0.1:8000/. Для входа в /admin/ создайте
суперпользователя командой `python manage.py createsuperuser`.
SQLite создаётся локально при миграции.
