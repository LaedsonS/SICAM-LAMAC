from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import CadastroMaquinaForm, EdicaoMaquinaForm, RegistrarManutencao, CadastroSolicitacao, EdicaoSolicitacaoForm
from .models import Maquina, Solicitacao, Manutencao
from usuarios.models import Usuario

# Create your views here.
def criarSolicitacao(request):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login_usuario')

    usuario = Usuario.objects.get(id=usuario_id)
    if request.method == 'POST':
        form = CadastroSolicitacao(request.POST)
        if form.is_valid():
            dados = form.cleaned_data
            Solicitacao.objects.create(
                modelo_computador = dados['modelo_computador'],
                problema = dados['problema'],
                descricao = dados['descricao'],
                usuario = usuario
            )

            return redirect('inicio')
    else:
        form = CadastroSolicitacao()
    return render(request, 'maquina/CriarSolicitacao.html', {'form':form})

def removerSolicitacao(request, id):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login_usuario')

    solicitacao = get_object_or_404(Solicitacao, id=id, usuario_id=usuario_id)

    if request.method == 'POST':
        solicitacao.delete()

    return redirect('inicio')

def editarSolicitacao(request, id):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login_usuario')

    solicitacao = get_object_or_404(Solicitacao, id=id, usuario_id=usuario_id)
    
    if request.method == 'POST':
        form = EdicaoSolicitacaoForm(request.POST)

        if form.is_valid():
            dados = form.cleaned_data
        
            if dados['proprietario']:
                solicitacao.usuario = dados['proprietario']
            if dados['modelo_maquina']:
                solicitacao.modelo_computador = dados['modelo_maquina']
            if dados['problema']:
                solicitacao.problema = dados['problema']
            if dados['data']:
                solicitacao.data = dados['data']
            solicitacao.descricao = dados['descricao']
            
            messages.success(request, 'Solicitação atualizada com sucesso!')
            solicitacao.save()

            return redirect('inicio')
    else:
        form = EdicaoSolicitacaoForm(initial={
            'modelo_maquina': solicitacao.modelo_computador,
            'problema': solicitacao.problema,
            'descricao': solicitacao.descricao,
            'data': solicitacao.data,
            'proprietario': solicitacao.usuario,
        })

    return render(request, 'maquina/EdicaoSolicitacao.html', {'form':form, 'solicitacao' : solicitacao})

def adicionarMaquina(request):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login_usuario')

    usuario = Usuario.objects.get(id=usuario_id)
    if request.method == 'POST':
        form = CadastroMaquinaForm(request.POST)

        if form.is_valid():
            dados = form.cleaned_data
            Maquina.objects.create(
                modelo_computador = dados['modelo_computador'],
                modelo_processador = dados['modelo_processador'],
                defeito = dados['defeito'],
                usuario = usuario
            )
            return redirect('inicio')
    else:
        form = CadastroMaquinaForm()
    return render(request, 'maquina/AdicionarMaquina.html', {'form':form})

def verMaquinas(request):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login_usuario')

    maquinas = (Maquina.objects.select_related('usuario')).order_by('data')

    return render(request, 'maquina/MostrarMaquinas.html', {'maquinas': maquinas})

def removerMaquina(request, id):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login_usuario')
    
    maquina = get_object_or_404(Maquina, id=id, usuario_id=usuario_id)

    if request.method =='POST':
        maquina.delete()

    return redirect('ver_maquinas')

def editarMaquina(request, id):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login_usuario')

    maquina = get_object_or_404(Maquina, id=id, usuario_id=usuario_id)
    
    if request.method == 'POST':
        form = EdicaoMaquinaForm(request.POST)

        if form.is_valid():
            dados = form.cleaned_data

            if dados['proprietario']:
                maquina.usuario = dados['proprietario']
            if dados['modelo_computador']:
                maquina.modelo_computador = dados['modelo_computador']
            if dados['modelo_processador']:
                maquina.modelo_processador = dados['modelo_processador']
            if dados['defeito']:
                maquina.defeito = dados['defeito']
            
            messages.success(request, 'Ma´quina atualizada com sucesso!')
            maquina.save()

            return redirect('inicio')
    else:
        form = EdicaoMaquinaForm(initial={
            'proprietario': maquina.usuario,
            'modelo_computador': maquina.modelo_computador,
            'modelo_processador': maquina.modelo_processador,
            'defeito': maquina.defeito,
            
        })

    return render(request, 'maquina/EdicaoMaquina.html', {'form':form, 'maquina' : maquina})
    
def registrarManutencao(request):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
            return redirect('login_usuario')
    
    if request.method == 'POST':
        form = RegistrarManutencao(request.POST)
        usuario = Usuario.objects.get(id = usuario_id)

        if form.is_valid():
            dados = form.cleaned_data
            Manutencao.objects.create(
                maquina = dados['maquina'],
                procedimento = dados['procedimento'],
                data = dados['data'],
                tecnico = usuario
            )
            return redirect('inicio')
    else:
        form = RegistrarManutencao()
    return render(request, 'maquina/RegistrarManutencao.html',{'form':form})

def buscar(request):
    return render(request, 'maquina/BuscarMaquina.html')

def verManutencoes(request):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login_usuario')

    manutencoes = (Manutencao.objects.select_related('maquina', 'tecnico')).order_by('data')

    return render(request, 'maquina/MostrarManutencoes.html', {'manutencoes': manutencoes})
