from rest_framework import status
from rest_framework.test import APITestCase
from leitores.models import Leitor
from livros.models import Livro
from .models import Emprestimo


class EmprestimoCRUDTest(APITestCase):
    def setUp(self):
        self.leitor = Leitor.objects.create(nome='Maria Souza', email='maria@email.com', senha='123456')
        self.livro = Livro.objects.create(
            titulo='Dom Casmurro', autor='Machado de Assis', genero='FICCAO', ano_publicacao=1899)
        self.emprestimo = Emprestimo.objects.create(
            data_emprestimo='2026-11-30', data_devolucao='2026-12-14', leitor=self.leitor, livro=self.livro)

    def test_criar(self):
        dados = {'data_emprestimo': '2026-12-01', 'data_devolucao': '2026-12-15',
                 'leitor': self.leitor.id, 'livro': self.livro.id}
        resposta = self.client.post('/api/emprestimos/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertEqual(resposta.data['status'], 'EMPRESTADO')
        self.assertEqual(resposta.data['leitor_nome'], 'Maria Souza')
        self.assertEqual(resposta.data['livro_titulo'], 'Dom Casmurro')

    def test_listar(self):
        resposta = self.client.get('/api/emprestimos/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 1)

    def test_buscar(self):
        resposta = self.client.get(f'/api/emprestimos/{self.emprestimo.id}/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data['livro'], self.livro.id)

    def test_atualizar_put(self):
        dados = {'data_emprestimo': '2026-11-30', 'data_devolucao': '2026-12-20', 'status': 'DEVOLVIDO',
                 'leitor': self.leitor.id, 'livro': self.livro.id}
        resposta = self.client.put(f'/api/emprestimos/{self.emprestimo.id}/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data['status'], 'DEVOLVIDO')

    def test_atualizar_patch(self):
        resposta = self.client.patch(
            f'/api/emprestimos/{self.emprestimo.id}/', {'data_devolucao': '2026-12-20'}, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)

    def test_apagar(self):
        resposta = self.client.delete(f'/api/emprestimos/{self.emprestimo.id}/')
        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Emprestimo.objects.count(), 0)

    def test_leitor_inexistente(self):
        dados = {'data_emprestimo': '2026-12-01', 'data_devolucao': '2026-12-15', 'leitor': 999, 'livro': self.livro.id}
        resposta = self.client.post('/api/emprestimos/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_patch_data_invalida(self):
        resposta = self.client.patch(
            f'/api/emprestimos/{self.emprestimo.id}/', {'data_devolucao': '2026-11-01'}, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_ativos_e_filtro(self):
        Emprestimo.objects.create(data_emprestimo='2026-11-01', data_devolucao='2026-11-10',
                                  status='DEVOLVIDO', leitor=self.leitor, livro=self.livro)
        self.assertEqual(len(self.client.get('/api/emprestimos/ativos/').data), 1)
        self.assertEqual(len(self.client.get('/api/emprestimos/?status=devolvido').data), 1)
        self.assertEqual(len(self.client.get('/api/emprestimos/').data), 2)
