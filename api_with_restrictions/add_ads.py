import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'api_with_restrictions.settings')
django.setup()

from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from advertisements.models import Advertisement, AdvertisementStatusChoices, FavoriteAdvertisement
from django.utils import timezone
from datetime import timedelta


def main():
    print("Создание тестовых данных...")

    # Создаем пользователей
    users_data = [
        {'username': 'alex', 'email': 'alex@example.com', 'password': 'password123'},
        {'username': 'maria', 'email': 'maria@example.com', 'password': 'password123'},
        {'username': 'ivan', 'email': 'ivan@example.com', 'password': 'password123'},
        {'username': 'admin', 'email': 'admin@example.com', 'password': 'admin123', 'is_staff': True},
    ]

    users = {}
    for data in users_data:
        user, created = User.objects.get_or_create(
            username=data['username'],
            defaults={'email': data['email'], 'is_active': True}
        )
        if created:
            user.set_password(data['password'])
            user.is_staff = data.get('is_staff', False)
            user.save()
            print(f"Создан пользователь: {user.username}")
        users[data['username']] = user

    # Создаем токены
    for username, user in users.items():
        token, created = Token.objects.get_or_create(user=user)
        if created:
            print(f"Токен для {username}: {token.key}")

    # Создаем объявления
    ads = [
        # Алекс
        {'title': 'Продам велосипед Stels', 'description': 'Горный велосипед', 'status': 'OPEN', 'creator': 'alex'},
        {'title': 'Сдам квартиру', 'description': 'В центре города', 'status': 'OPEN', 'creator': 'alex'},
        {'title': 'Услуги репетитора', 'description': 'Математика для школьников', 'status': 'OPEN', 'creator': 'alex'},
        {'title': 'Продам iPhone', 'description': 'iPhone 13 Pro', 'status': 'OPEN', 'creator': 'alex'},
        {'title': 'Ищу работу', 'description': 'Python-разработчик', 'status': 'OPEN', 'creator': 'alex'},
        {'title': 'Продал диван', 'description': 'Диван IKEA', 'status': 'CLOSED', 'creator': 'alex'},
        {'title': 'Новая идея', 'description': 'Для стартапа', 'status': 'DRAFT', 'creator': 'alex'},

        # Мария
        {'title': 'Куплю автомобиль', 'description': 'Toyota Camry', 'status': 'OPEN', 'creator': 'maria'},
        {'title': 'Требуется няня', 'description': 'Для ребенка 4 лет', 'status': 'OPEN', 'creator': 'maria'},
        {'title': 'Продаю книги', 'description': 'Коллекция классики', 'status': 'OPEN', 'creator': 'maria'},
        {'title': 'Нашла кошку', 'description': 'Ищем хозяев', 'status': 'CLOSED', 'creator': 'maria'},

        # Иван
        {'title': 'Услуги фотографа', 'description': 'На свадьбу', 'status': 'OPEN', 'creator': 'ivan'},
        {'title': 'Продам гитару', 'description': 'Fender акустическая', 'status': 'OPEN', 'creator': 'ivan'},
        {'title': 'Ищу партнера', 'description': 'Для игры в теннис', 'status': 'OPEN', 'creator': 'ivan'},
        {'title': 'Продам компьютер', 'description': 'Для офисных задач', 'status': 'DRAFT', 'creator': 'ivan'},
    ]

    for ad_data in ads:
        ad, created = Advertisement.objects.get_or_create(
            title=ad_data['title'],
            creator=users[ad_data['creator']],
            defaults={
                'description': ad_data['description'],
                'status': ad_data['status']
            }
        )
        if created:
            print(f"Создано объявление: {ad.title}")

    # Создаем избранные
    # Мария добавляет объявления Алекса в избранное
    alex_ads = Advertisement.objects.filter(creator=users['alex'], status='OPEN')[:3]
    for ad in alex_ads:
        fav, created = FavoriteAdvertisement.objects.get_or_create(
            user=users['maria'],
            advertisement=ad
        )
        if created:
            print(f"Мария добавила в избранное: {ad.title}")

    print("\nТестовые данные созданы!")
    print(f"Пользователей: {User.objects.count()}")
    print(f"Объявлений: {Advertisement.objects.count()}")
    print(f"Избранных: {FavoriteAdvertisement.objects.count()}")


if __name__ == '__main__':
    main()