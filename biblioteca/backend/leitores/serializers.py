from django.contrib.auth.hashers import make_password
from rest_framework import serializers

from .models import Leitor


class LeitorSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(max_length=254)

    class Meta:
        model = Leitor
        fields = ['id', 'nome', 'email', 'senha', 'data_cadastro']
        extra_kwargs = {
            'senha': {'write_only': True},
        }

    def validate_email(self, email):
        email = email.strip().lower()
        repetidos = Leitor.objects.filter(email__iexact=email)
        if self.instance:
            repetidos = repetidos.exclude(pk=self.instance.pk)
        if repetidos.exists():
            raise serializers.ValidationError('Já existe um leitor com este e-mail.')
        return email

    def validate_senha(self, senha):
        return make_password(senha)
