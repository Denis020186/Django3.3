from django.contrib.auth.models import User
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from advertisements.models import Advertisement, AdvertisementStatusChoices


class UserSerializer(serializers.ModelSerializer):
    """Serializer для пользователя."""

    class Meta:
        model = User
        fields = ('id', 'username', 'first_name',
                  'last_name',)


class AdvertisementSerializer(serializers.ModelSerializer):
    """Serializer для объявления."""

    creator = UserSerializer(
        read_only=True,
    )

    class Meta:
        model = Advertisement
        fields = ('id', 'title', 'description', 'creator',
                  'status', 'created_at', 'updated_at')
        read_only_fields = ['creator', 'created_at', 'updated_at']

    def create(self, validated_data):
        """Метод для создания"""
        validated_data["creator"] = self.context["request"].user
        return super().create(validated_data)

    def validate(self, data):
        """Метод для валидации. Вызывается при создании и обновлении."""

        request = self.context.get('request')
        if not request:
            return data

        user = request.user
        method = request.method

        # Проверяем количество открытых объявлений
        if method in ['POST', 'PUT', 'PATCH']:
            # Определяем новый статус
            new_status = data.get('status')

            # Если статус не указан, используем существующий или OPEN по умолчанию
            if not new_status:
                if self.instance:
                    new_status = self.instance.status
                else:
                    new_status = AdvertisementStatusChoices.OPEN

            # Если статус OPEN, проверяем лимит
            if new_status == AdvertisementStatusChoices.OPEN:
                # Получаем текущее количество OPEN объявлений пользователя
                open_count = Advertisement.objects.filter(
                    creator=user,
                    status=AdvertisementStatusChoices.OPEN
                ).count()

                # Если создаем новое, увеличиваем счетчик
                if method == 'POST':
                    open_count += 1

                # Если редактируем существующее и меняем статус на OPEN
                elif self.instance and self.instance.status != AdvertisementStatusChoices.OPEN:
                    open_count += 1

                # Проверяем лимит
                if open_count > 10:
                    raise ValidationError(
                        f'User cannot have more than 10 open advertisements. '
                        f'Current count: {open_count}'
                    )

        return data