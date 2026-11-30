from rest_framework import status
from rest_framework.test import APITestCase
from .models import Livro


class LivroCRUDTest(APITestCase):
    def setUp(self):
        self.livro = Livro.objects.create(
            titulo='Dom Casmurro', autor='Machado de Assis', genero='FICCAO', ano_publicacao=1899)

    def test_criar(self):
        dados = {'titulo': 'Clean Code', 'autor': 'Robert Martin', 'genero': 'TECNICO', 'ano_publicacao': 2008}
        resposta = self.client.post('/api/livros/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertIn('id', resposta.data)

    def test_listar(self):
        resposta = self.client.get('/api/livros/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 1)

    def test_buscar(self):
        resposta = self.client.get(f'/api/livros/{self.livro.id}/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data['titulo'], 'Dom Casmurro')

    def test_atualizar_put(self):
        dados = {'titulo': 'Memórias Póstumas', 'autor': 'Machado de Assis', 'genero': 'FICCAO', 'ano_publicacao': 1881}
        resposta = self.client.put(f'/api/livros/{self.livro.id}/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data['titulo'], 'Memórias Póstumas')

    def test_atualizar_patch(self):
        resposta = self.client.patch(f'/api/livros/{self.livro.id}/', {'ano_publicacao': 1900}, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data['ano_publicacao'], 1900)

    def test_apagar(self):
        resposta = self.client.delete(f'/api/livros/{self.livro.id}/')
        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Livro.objects.count(), 0)

    def test_nao_encontrado(self):
        resposta = self.client.get('/api/livros/999/')
        self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(resposta.data, {'detail': 'Livro não encontrado.'})

    def test_ano_invalido(self):
        dados = {'titulo': 'Velho', 'autor': 'X', 'genero': 'DIDATICO', 'ano_publicacao': 1400}
        resposta = self.client.post('/api/livros/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resposta.data['ano_publicacao'][0], 'Ano de publicação inválido.')

    def test_genero_inexistente(self):
        dados = {'titulo': 'X', 'autor': 'Y', 'genero': 'POESIA', 'ano_publicacao': 2000}
        resposta = self.client.post('/api/livros/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('genero', resposta.data)

    def test_campo_faltando(self):
        resposta = self.client.post('/api/livros/', {'titulo': 'Sem autor'}, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('autor', resposta.data)

    def test_put_incompleto(self):
        resposta = self.client.put(f'/api/livros/{self.livro.id}/', {'titulo': 'Só título'}, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
