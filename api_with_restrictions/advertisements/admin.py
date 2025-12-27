from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

from advertisements.models import Advertisement, FavoriteAdvertisement


@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    list_display = ('title', 'creator', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(FavoriteAdvertisement)
class FavoriteAdvertisementAdmin(admin.ModelAdmin):
    list_display = ('user', 'advertisement', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'advertisement__title')


# Регистрируем стандартный UserAdmin
admin.site.unregister(User)
admin.site.register(User, UserAdmin)