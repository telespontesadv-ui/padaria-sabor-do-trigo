import uuid
from decimal import Decimal
from django.db import migrations, models
import django.db.models.deletion
import django.core.validators
class Migration(migrations.Migration):
    initial=True
    dependencies=[]
    operations=[
        migrations.CreateModel(name='Produto',fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('nome',models.CharField(max_length=100)),('categoria',models.CharField(max_length=40)),('descricao',models.CharField(max_length=200)),('preco',models.DecimalField(decimal_places=2,max_digits=8,validators=[django.core.validators.MinValueValidator(Decimal('0.01'))])),('estoque',models.PositiveIntegerField(default=0)),('icone',models.CharField(default='🍞',max_length=20)),('ativo',models.BooleanField(default=True))]),
        migrations.CreateModel(name='Pedido',fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('protocolo',models.UUIDField(default=uuid.uuid4,editable=False,unique=True)),('cliente',models.CharField(max_length=100)),('telefone',models.CharField(max_length=25)),('modalidade',models.CharField(choices=[('retirada','Retirada na loja'),('entrega','Entrega')],max_length=10)),('endereco',models.CharField(blank=True,max_length=250)),('status',models.CharField(choices=[('recebido','Recebido'),('preparo','Em preparo'),('pronto','Pronto / em rota'),('concluido','Concluído')],default='recebido',max_length=12)),('criado_em',models.DateTimeField(auto_now_add=True)),('total',models.DecimalField(decimal_places=2,max_digits=10))]),
        migrations.CreateModel(name='ItemPedido',fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('quantidade',models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)])),('preco_unitario',models.DecimalField(decimal_places=2,max_digits=8)),('pedido',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name='itens',to='loja.pedido')),('produto',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to='loja.produto'))])]
