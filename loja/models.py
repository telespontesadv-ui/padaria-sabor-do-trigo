from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
from uuid import uuid4

class Produto(models.Model):
    nome = models.CharField(max_length=100)
    categoria = models.CharField(max_length=40)
    descricao = models.CharField(max_length=200)
    preco = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    estoque = models.PositiveIntegerField(default=0)
    icone = models.CharField(max_length=20, default='🍞')
    ativo = models.BooleanField(default=True)
    def __str__(self): return self.nome

class Pedido(models.Model):
    MODOS = [('retirada','Retirada na loja'),('entrega','Entrega')]
    STATUS = [('recebido','Recebido'),('preparo','Em preparo'),('pronto','Pronto / em rota'),('concluido','Concluído')]
    protocolo = models.UUIDField(default=uuid4, unique=True, editable=False)
    cliente = models.CharField(max_length=100)
    telefone = models.CharField(max_length=25)
    modalidade = models.CharField(max_length=10, choices=MODOS)
    endereco = models.CharField(max_length=250, blank=True)
    status = models.CharField(max_length=12, choices=STATUS, default='recebido')
    criado_em = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self): return f'Pedido {self.pk} - {self.cliente}'

class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido,on_delete=models.CASCADE,related_name='itens')
    produto = models.ForeignKey(Produto,on_delete=models.PROTECT)
    quantidade = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    preco_unitario = models.DecimalField(max_digits=8,decimal_places=2)
    def __str__(self): return f'{self.quantidade} x {self.produto.nome}'
