from django.http import HttpResponse


def home(request):
    """Домашняя страница с ссылками на API."""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>API для приложения с объявлениями</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            h1 { color: #333; }
            .endpoint { background: #f5f5f5; padding: 15px; margin: 10px 0; border-radius: 5px; }
            code { background: #eee; padding: 2px 5px; border-radius: 3px; }
            a { color: #0066cc; text-decoration: none; }
            a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <h1>📢 API для приложения с объявлениями</h1>
        <p>Это бэкенд для мобильного приложения с объявлениями.</p>

        <h2>📋 Доступные эндпоинты:</h2>

        <div class="endpoint">
            <h3><a href="/api/advertisements/">📄 Список объявлений</a></h3>
            <p><code>GET /api/advertisements/</code></p>
            <p>Просмотр всех объявлений. Фильтрация по статусу, дате, создателю.</p>
        </div>

        <div class="endpoint">
            <h3><a href="/admin/">🔐 Административная панель</a></h3>
            <p><code>GET /admin/</code></p>
            <p>Управление пользователями, объявлениями и токенами.</p>
        </div>

        <h2>🔧 Примеры использования API:</h2>

        <div class="endpoint">
            <h3>Создание объявления:</h3>
            <p><code>POST /api/advertisements/</code></p>
            <pre>
{
    "title": "Продам велосипед",
    "description": "Отличный велосипед, почти новый",
    "status": "OPEN"
}
            </pre>
            <p><strong>Заголовок:</strong> <code>Authorization: Token ваш_токен</code></p>
        </div>

        <div class="endpoint">
            <h3>Фильтрация объявлений:</h3>
            <ul>
                <li>По статусу: <code>/api/advertisements/?status=OPEN</code></li>
                <li>По создателю: <code>/api/advertisements/?creator=1</code></li>
                <li>По дате: <code>/api/advertisements/?created_at_before=2024-01-01</code></li>
            </ul>
        </div>

        <h2>📝 Требования:</h2>
        <ul>
            <li>✅ Авторизация через токен</li>
            <li>✅ Не более 10 открытых объявлений у пользователя</li>
            <li>✅ Только автор может редактировать/удалять свои объявления</li>
            <li>✅ Администраторы имеют полный доступ</li>
            <li>✅ Лимиты запросов: 10/мин для анонимов, 20/мин для авторизованных</li>
        </ul>

        <p style="margin-top: 30px; color: #666;">
            🚀 <strong>Проект успешно запущен!</strong> Перейдите к <a href="/api/advertisements/">API</a> или <a href="/admin/">админке</a>.
        </p>
    </body>
    </html>
    """
    return HttpResponse(html)