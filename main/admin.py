from django.contrib import admin
from .models import Muallif, Janr
from .models import Kitob,KitobNusxa,Ijara



@admin.register(Kitob)
class KitobAdmin(admin.ModelAdmin):
    list_display = ('nomi', 'muallif', 'til', 'narx', 'mavjud')

    list_filter = ('mavjud', 'til', 'janrlar')

    search_fields = ('nomi', 'muallif__nomi')


@admin.register(Muallif)
class MuallifAdmin(admin.ModelAdmin):
    list_display = ('nomi',)



@admin.register(Janr)
class JanrAdmin(admin.ModelAdmin):
    list_display = ('nomi',)


@admin.register(KitobNusxa)
class KitobNusxaAdmin(admin.ModelAdmin):
    list_display = ('kitob', 'inverter_raqami', 'holati')


@admin.register(Ijara)
class IjaraAdmin(admin.ModelAdmin):
    list_display = ('nusxa', 'oluchi', 'olingan_sana')