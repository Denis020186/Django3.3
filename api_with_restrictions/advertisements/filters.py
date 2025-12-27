from django_filters import rest_framework as filters
from django_filters import DateFromToRangeFilter

from advertisements.models import Advertisement


class AdvertisementFilter(filters.FilterSet):
    """Фильтры для объявлений."""

    created_at = DateFromToRangeFilter()
    creator = filters.NumberFilter(field_name='creator__id')
    status = filters.CharFilter(field_name='status')

    class Meta:
        model = Advertisement
        fields = ['creator', 'status', 'created_at']