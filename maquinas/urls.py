from django.urls import path
from . import views

urlpatterns = [
    path('solicitacao/', views.solicitacao, name='criar_solicitacao'),
    path('solicitacao/<int:id>/remover/', views.removerSolicitacao, name='remover_solicitacao'),
    path('solicitacao/<int:id>/editar/', views.editarSolicitacao, name='editar_solicitacao'),
    path('adicionarMaquina/', views.adicionarMaquina, name='adicionar_maquina'),
    path('verMaquinas/', views.verMaquinas, name='ver_maquinas'),
    path('buscar/', views.buscar, name='buscar_maquina'),
    path('editar/', views.editarMaquina, name='editar_maquina'),
    path('registrarManutencao/', views.registrarManutencao, name='registrar_manutencao'),
    path('verManutencao/', views.verManutencoes, name='ver_manutencoes'),
    path('remover/', views.removerMaquina, name='remover_maquina')
]