from django.contrib import admin
from .models import Produto,Pedido,ItemPedido
@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display=('nome','categoria','preco','estoque','ativo')
    list_filter=('categoria','ativo')
    search_fields=('nome',)
class ItemInline(admin.TabularInline):
    model=ItemPedido
    extra=0
    readonly_fields=('produto','quantidade','preco_unitario')
    can_delete=False
    def has_add_permission(self,request,obj=None): return False
@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display=('id','cliente','modalidade','status','total','criado_em')
    list_filter=('status','modalidade')
    readonly_fields=('protocolo','cliente','telefone','modalidade','endereco','total','criado_em')
    inlines=[ItemInline]
    def has_add_permission(self,request): return False
    def has_delete_permission(self,request,obj=None): return False
