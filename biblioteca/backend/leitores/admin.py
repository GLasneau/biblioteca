from django.contrib import admin
from django.contrib.auth.hashers import make_password

from .models import Leitor


@admin.register(Leitor)
class LeitorAdmin(admin.ModelAdmin):
    list_display = ['nome', 'email', 'data_cadastro']

    def save_model(self, request, obj, form, change):
        if 'senha' in form.changed_data:
            obj.senha = make_password(obj.senha)
        super().save_model(request, obj, form, change)
