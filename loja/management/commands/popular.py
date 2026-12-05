from django.core.management.base import BaseCommand
from loja.models import Produto
from decimal import Decimal
PRODUTOS=[('Pão francês','Pães','Crocante por fora, macio por dentro. Unidade.','0.90',100,'🥖'),('Pão de queijo','Salgados','Quentinho, com queijo e sabor caseiro. Unidade.','3.50',40,'🧀'),('Croissant','Salgados','Massa folhada amanteigada. Unidade.','7.90',25,'🥐'),('Bolo de cenoura','Doces','Fatia com cobertura de chocolate.','8.50',20,'🍰'),('Pão integral','Pães','Pão artesanal com grãos. Unidade.','12.90',15,'🍞'),('Café coado','Bebidas','Café fresco, 200 ml.','5.00',50,'☕')]
class Command(BaseCommand):
    help='Insere produtos fictícios de demonstração sem sobrescrever os existentes.'
    def handle(self,*args,**options):
        for nome,categoria,descricao,preco,estoque,icone in PRODUTOS:
            Produto.objects.get_or_create(nome=nome,defaults=dict(categoria=categoria,descricao=descricao,preco=Decimal(preco),estoque=estoque,icone=icone))
        self.stdout.write(self.style.SUCCESS('Catálogo de demonstração disponível.'))
