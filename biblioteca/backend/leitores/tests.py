from django.contrib.auth.hashers import check_password
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Leitor


class LeitorCRUDTest(APITestCase):
    def setUp(self):
        self.leitor = Leitor.objects.create(nome='Maria Souza', email='maria@email.com', senha='123456')

    def test_criar(self):
        dados = {'nome': 'João', 'email': 'joao@email.com', 'senha': 'abc'}
        resposta = self.client.post('/api/leitores/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertNotIn('senha', resposta.data)

    def test_listar(self):
        resposta = self.client.get('/api/leitores/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 1)
        self.assertNotIn('senha', resposta.data[0])

    def test_buscar(self):
        resposta = self.client.get(f'/api/leitores/{self.leitor.id}/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data['nome'], 'Maria Souza')

    def test_atualizar_put(self):
        dados = {'nome': 'Maria S.', 'email': 'maria@email.com', 'senha': 'nova'}
        resposta = self.client.put(f'/api/leitores/{self.leitor.id}/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertNotIn('senha', resposta.data)

    def test_atualizar_patch(self):
        resposta = self.client.patch(f'/api/leitores/{self.leitor.id}/', {'nome': 'Maria'}, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data['nome'], 'Maria')

    def test_apagar(self):
        resposta = self.client.delete(f'/api/leitores/{self.leitor.id}/')
        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Leitor.objects.count(), 0)

    def test_email_repetido(self):
        dados = {'nome': 'Outra', 'email': 'maria@email.com', 'senha': 'abc'}
        resposta = self.client.post('/api/leitores/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_email_repetido_maiusculo(self):
        dados = {'nome': 'Outra', 'email': 'MARIA@email.com', 'senha': 'abc'}
        resposta = self.client.post('/api/leitores/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_put_mesmo_email(self):
        dados = {'nome': 'Maria', 'email': 'maria@email.com', 'senha': 'nova'}
        resposta = self.client.put(f'/api/leitores/{self.leitor.id}/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)

    def test_senha_salva_com_hash(self):
        dados = {'nome': 'João', 'email': 'joao@email.com', 'senha': 'abc'}
        resposta = self.client.post('/api/leitores/', dados, format='json')
        leitor = Leitor.objects.get(id=resposta.data['id'])
        self.assertNotEqual(leitor.senha, 'abc')
        self.assertTrue(check_password('abc', leitor.senha))
