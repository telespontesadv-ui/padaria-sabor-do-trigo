from decimal import Decimal
from django.test import TestCase
from django.urls import reverse
from .models import Produto, Pedido
class CompraTests(TestCase):
    def setUp(self):
        self.produto=Produto.objects.create(nome='Pão',categoria='Pães',descricao='Fresco',preco=Decimal('0.90'),estoque=3)
    def test_catalogo(self):
        self.assertContains(self.client.get(reverse('catalogo')),'Pão')
    def test_pedido_retirada(self):
        self.client.post(reverse('adicionar',args=[self.produto.pk]))
        self.client.post(reverse('adicionar',args=[self.produto.pk]))
        resposta=self.client.post(reverse('finalizar'),{'cliente':'Cliente teste','telefone':'61999999999','modalidade':'retirada','endereco':''})
        pedido=Pedido.objects.get()
        self.assertRedirects(resposta,reverse('confirmacao',args=[pedido.protocolo]))
        self.assertEqual(pedido.total,Decimal('1.80'))
        self.produto.refresh_from_db()
        self.assertEqual(self.produto.estoque,1)
        self.assertEqual(pedido.itens.get().quantidade,2)
    def test_entrega_sem_endereco(self):
        self.client.post(reverse('adicionar',args=[self.produto.pk]))
        resposta=self.client.post(reverse('finalizar'),{'cliente':'Teste','telefone':'61','modalidade':'entrega','endereco':''})
        self.assertContains(resposta,'Informe o endereço para entrega.')
        self.assertFalse(Pedido.objects.exists())
    def test_limite_estoque(self):
        for _ in range(4): self.client.post(reverse('adicionar',args=[self.produto.pk]))
        self.assertEqual(self.client.session['carrinho'][str(self.produto.pk)],3)
    def test_remocao(self):
        self.client.post(reverse('adicionar',args=[self.produto.pk]))
        self.client.post(reverse('atualizar',args=[self.produto.pk]),{'quantidade':0})
        self.assertEqual(self.client.session['carrinho'],{})
