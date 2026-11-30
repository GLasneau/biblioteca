from django.urls import path
from .views import livros_lista, livro_detalhe

urlpatterns = [
    path('livros/', livros_lista),
    path('livros/<int:id>/', livro_detalhe),
]
