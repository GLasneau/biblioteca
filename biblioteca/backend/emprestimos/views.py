from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Emprestimo
from .serializers import EmprestimoSerializer


class EmprestimoViewSet(viewsets.ModelViewSet):
    queryset = Emprestimo.objects.select_related('leitor', 'livro')
    serializer_class = EmprestimoSerializer

    def get_queryset(self):
        emprestimos = super().get_queryset()
        status = self.request.query_params.get('status')
        if status:
            emprestimos = emprestimos.filter(status=status.upper())
        return emprestimos

    @action(detail=False, methods=['get'])
    def ativos(self, request):
        emprestimos = self.queryset.filter(status='EMPRESTADO')
        serializer = self.get_serializer(emprestimos, many=True)
        return Response(serializer.data)
