from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Receita
from .forms import ReceitaForm, RegistroUsuarioForm
from django.contrib.auth import login as auth_login

def home(request):
    busca = request.GET.get('busca', '')
    if busca:
        receitas = Receita.objects.filter(titulo__icontains=busca)
    else:
        receitas = Receita.objects.all().order_by('-criado_em')
    return render(request, 'receitas/home.html', {'receitas': receitas, 'busca': busca})

def receita_detail(request, id):
    receita = get_object_or_404(Receita, id=id)
    return render(request, 'receitas/receita_detail.html', {'receita': receita})

@login_required
def nova_receita(request):
    if request.method == 'POST':
        form = ReceitaForm(request.POST, request.FILES)
        if form.is_valid():
            receita = form.save(commit=False)
            receita.autor = request.user
            receita.save()
            return redirect('home')
    else:
        form = ReceitaForm()
    return render(request, 'receitas/receita_form.html', {'form': form})

@login_required
def editar_receita(request, id):
    receita = get_object_or_404(Receita, id=id, autor=request.user)
    if request.method == 'POST':
        form = ReceitaForm(request.POST, request.FILES, instance=receita)
        if form.is_valid():
            form.save()
            return redirect('receita_detail', id=receita.id)
    else:
        form = ReceitaForm(instance=receita)
    return render(request, 'receitas/receita_form.html', {'form': form})

@login_required
def deletar_receita(request, id):
    receita = get_object_or_404(Receita, id=id, autor=request.user)
    if request.method == 'POST':
        receita.delete()
        return redirect('home')
    return render(request, 'receitas/receita_confirm_delete.html', {'receita': receita})

def registrar(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('home')
    else:
        form = RegistroUsuarioForm()
    return render(request, 'receitas/register.html', {'form': form})
