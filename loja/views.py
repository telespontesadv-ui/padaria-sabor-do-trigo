from decimal import Decimal
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import Produto, Pedido, ItemPedido
from .forms import PedidoForm

def moeda(valor): return f'{valor:.2f}'.replace('.', ',')

def catalogo(request):
    produtos = Produto.objects.filter(ativo=True).order_by('id')
    categoria = request.GET.get('categoria','')
    busca = request.GET.get('q','').strip()
    categorias = list(produtos.order_by('categoria').values_list('categoria',flat=True).distinct())
    if categoria: produtos = produtos.filter(categoria=categoria)
    if busca: produtos = produtos.filter(nome__icontains=busca)
    return render(request,'loja/catalogo.html',{'produtos':produtos,'categorias':categorias,'categoria':categoria,'busca':busca,'contagem':sum(request.session.get('carrinho',{}).values())})

def linhas_carrinho(request):
    carrinho = request.session.get('carrinho',{})
    linhas=[]
    total=Decimal('0.00')
    for produto in Produto.objects.filter(pk__in=carrinho.keys(),ativo=True).order_by('id'):
        qtd = carrinho[str(produto.pk)]
        subtotal = produto.preco*qtd
        linhas.append({'produto':produto,'quantidade':qtd,'subtotal':subtotal})
        total += subtotal
    return linhas,total

@require_POST
def adicionar(request,pk):
    produto=get_object_or_404(Produto,pk=pk,ativo=True)
    carrinho=request.session.get('carrinho',{})
    qtd=carrinho.get(str(pk),0)+1
    if qtd <= produto.estoque:
        carrinho[str(pk)]=qtd
        request.session['carrinho']=carrinho
        messages.success(request,'Produto adicionado ao carrinho.')
    else: messages.error(request,'Quantidade indisponível em estoque.')
    return redirect('catalogo')

@require_POST
def atualizar(request,pk):
    carrinho=request.session.get('carrinho',{})
    produto=get_object_or_404(Produto,pk=pk,ativo=True)
    try: qtd=int(request.POST.get('quantidade','0'))
    except ValueError: qtd=-1
    if qtd==0: carrinho.pop(str(pk),None)
    elif 0<qtd<=produto.estoque: carrinho[str(pk)]=qtd
    else: messages.error(request,'Quantidade inválida ou indisponível.')
    request.session['carrinho']=carrinho
    return redirect('carrinho')

def carrinho(request):
    linhas,total=linhas_carrinho(request)
    return render(request,'loja/carrinho.html',{'linhas':linhas,'total':total,'contagem':sum(x['quantidade'] for x in linhas)})

def finalizar(request):
    linhas,total=linhas_carrinho(request)
    if not linhas: return redirect('carrinho')
    form=PedidoForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        if len(linhas) != len(request.session.get('carrinho',{})):
            messages.error(request,'Há produtos indisponíveis. Revise o carrinho antes de confirmar.')
            request.session['carrinho']={str(l['produto'].pk):l['quantidade'] for l in linhas}
            return redirect('carrinho')
        try:
            with transaction.atomic():
                pedido=form.save(commit=False)
                pedido.total=Decimal('0.00')
                pedido.save()
                for linha in linhas:
                    p=Produto.objects.select_for_update().get(pk=linha['produto'].pk,ativo=True)
                    qtd=linha['quantidade']
                    # Atualização condicional também evita estoque negativo no SQLite.
                    from django.db.models import F
                    if not Produto.objects.filter(pk=p.pk,estoque__gte=qtd).update(estoque=F('estoque')-qtd):
                        raise ValueError('Estoque insuficiente: '+p.nome)
                    ItemPedido.objects.create(pedido=pedido,produto=p,quantidade=qtd,preco_unitario=p.preco)
                    pedido.total+=p.preco*qtd
                pedido.save(update_fields=['total'])
        except (ValueError,Produto.DoesNotExist) as erro:
            messages.error(request,str(erro))
        else:
            request.session['carrinho']={}
            return redirect('confirmacao',protocolo=pedido.protocolo)
    return render(request,'loja/finalizar.html',{'form':form,'linhas':linhas,'total':total,'contagem':sum(x['quantidade'] for x in linhas)})

def confirmacao(request,protocolo):
    pedido=get_object_or_404(Pedido,protocolo=protocolo)
    return render(request,'loja/confirmacao.html',{'pedido':pedido,'contagem':sum(request.session.get('carrinho',{}).values())})
