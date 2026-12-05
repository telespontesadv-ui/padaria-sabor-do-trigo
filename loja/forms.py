from django import forms
from .models import Pedido
class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['cliente','telefone','modalidade','endereco']
    def clean(self):
        dados = super().clean()
        if dados.get('modalidade') == 'entrega' and not dados.get('endereco'):
            self.add_error('endereco','Informe o endereço para entrega.')
        return dados
