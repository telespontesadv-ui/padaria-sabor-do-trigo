from django.urls import path
from . import views
urlpatterns=[path('',views.catalogo,name='catalogo'),path('carrinho/',views.carrinho,name='carrinho'),path('adicionar/<int:pk>/',views.adicionar,name='adicionar'),path('atualizar/<int:pk>/',views.atualizar,name='atualizar'),path('finalizar/',views.finalizar,name='finalizar'),path('pedido/<uuid:protocolo>/',views.confirmacao,name='confirmacao')]
