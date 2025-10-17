from django.shortcuts import render, redirect, get_object_or_404
from .models import Employe
from .forms import EmployeForm

def list_employes(request):
    employes = Employe.objects.all()
    return render(request, 'employe/list.html', {'employes': employes})


def ajouter_employe(request):
    if request.method == 'POST':
        form = EmployeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_employes')
    else:
        form = EmployeForm()
    return render(request, 'employe/formulaire.html', {'form': form})


def modifier_employe(request, id):
    employe_obj = get_object_or_404(Employe, id=id)
    form = EmployeForm(request.POST or None, instance=employe_obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('list_employes')
    return render(request, 'employe/formulaire.html', {'form': form})


def supprimer_employe(request, id):
    employe_obj = get_object_or_404(Employe, id=id)
    if request.method == 'POST':
        employe_obj.delete()
        return redirect('list_employes')
    return render(request, 'employe/supprimer.html', {'employe': employe_obj})
