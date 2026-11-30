from rest_framework import serializers
from .models import Emprestimo


class EmprestimoSerializer(serializers.ModelSerializer):
    leitor_nome = serializers.CharField(source='leitor.nome', read_only=True)
    livro_titulo = serializers.CharField(source='livro.titulo', read_only=True)

    class Meta:
        model = Emprestimo
        fields = [
            'id', 'data_emprestimo', 'data_devolucao', 'status',
            'leitor', 'leitor_nome', 'livro', 'livro_titulo',
        ]

    def validate(self, dados):
        data_emprestimo = dados.get('data_emprestimo')
        data_devolucao = dados.get('data_devolucao')
        if self.instance:
            data_emprestimo = data_emprestimo or self.instance.data_emprestimo
            data_devolucao = data_devolucao or self.instance.data_devolucao
        if data_devolucao <= data_emprestimo:
            raise serializers.ValidationError(
                'A data de devolução precisa ser depois da data do empréstimo.')
        return dados
