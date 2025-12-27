from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django_filters import rest_framework as filters
from django.db.models import Q

from advertisements.models import Advertisement, FavoriteAdvertisement
from advertisements.serializers import AdvertisementSerializer
from advertisements.filters import AdvertisementFilter


class AdvertisementViewSet(ModelViewSet):
    """ViewSet для объявлений."""

    queryset = Advertisement.objects.all()
    serializer_class = AdvertisementSerializer
    filter_backends = (filters.DjangoFilterBackend,)
    filterset_class = AdvertisementFilter

    def get_permissions(self):
        """Получение прав для действий."""
        if self.action in ["create", "update", "partial_update"]:
            return [IsAuthenticated()]
        elif self.action == "destroy":
            return [IsAuthenticated()]
        return []

    def get_queryset(self):
        """Фильтрация объявлений для пользователей."""
        queryset = super().get_queryset()
        user = self.request.user

        # Если пользователь не аутентифицирован, показываем только OPEN
        if not user.is_authenticated:
            return queryset.filter(status='OPEN')

        # Фильтрация по статусу
        status_filter = self.request.query_params.get('status', None)
        if status_filter:
            status_value = status_filter.upper()
            if status_value == 'DRAFT':
                # Черновики показываем только владельцу
                return queryset.filter(status='DRAFT', creator=user)
            return queryset.filter(status=status_value)

        # Показываем OPEN и CLOSED всем, DRAFT только владельцу
        return queryset.filter(
            Q(status='OPEN') |
            Q(status='CLOSED') |
            Q(status='DRAFT', creator=user)
        )

    def perform_create(self, serializer):
        """Создание объявления с автоматическим назначением создателя."""
        serializer.save(creator=self.request.user)

    def destroy(self, request, *args, **kwargs):
        """Удаление объявления."""
        instance = self.get_object()

        # Проверяем, является ли пользователь автором или администратором
        if instance.creator != request.user and not request.user.is_staff:
            return Response(
                {"detail": "You do not have permission to delete this advertisement."},
                status=status.HTTP_403_FORBIDDEN
            )

        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=False, permission_classes=[IsAuthenticated])
    def favorites(self, request):
        """Получение избранных объявлений пользователя."""
        favorite_ids = FavoriteAdvertisement.objects.filter(
            user=request.user
        ).values_list('advertisement_id', flat=True)

        favorites = Advertisement.objects.filter(id__in=favorite_ids)
        serializer = self.get_serializer(favorites, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post', 'delete'], permission_classes=[IsAuthenticated])
    def favorite(self, request, pk=None):
        """Добавление/удаление объявления в избранное."""
        advertisement = self.get_object()

        if request.method == 'POST':
            # Проверяем, что пользователь не добавляет свое объявление
            if advertisement.creator == request.user:
                return Response(
                    {"detail": "You cannot add your own advertisement to favorites"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Проверяем, не добавлено ли уже в избранное
            if FavoriteAdvertisement.objects.filter(
                    user=request.user,
                    advertisement=advertisement
            ).exists():
                return Response(
                    {"detail": "Advertisement already in favorites"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            FavoriteAdvertisement.objects.create(
                user=request.user,
                advertisement=advertisement
            )
            return Response(
                {"detail": "Advertisement added to favorites"},
                status=status.HTTP_200_OK
            )

        elif request.method == 'DELETE':
            favorite = FavoriteAdvertisement.objects.filter(
                user=request.user,
                advertisement=advertisement
            ).first()

            if favorite:
                favorite.delete()
                return Response(
                    {"detail": "Advertisement removed from favorites"},
                    status=status.HTTP_200_OK
                )

            return Response(
                {"detail": "Advertisement not in favorites"},
                status=status.HTTP_400_BAD_REQUEST
            )