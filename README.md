# MySite

Учебный проект на Django (доска объявлений).

## Где работать
Вся нужная часть — в папке **`ads/`**:
- шаблоны для вёрстки лежат в `ads/templates/ads/` (`MainPage.html` и `Detail.html`)
- теги Django (`{% ... %}` и `{{ ... }}`) в шаблонах не трогай, остальной HTML/CSS можно спокойно править

## Запуск (кратко)
```bash
git clone [https://github.com/Flygli/MySite.git](https://github.com/Flygli/MySite.git)
cd MySite
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py runserver
