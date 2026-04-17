from django.shortcuts import render

# Create your views here.

lista_eventos = []

def index(request):
    if request.method == 'POST':
        nome = request.POST.get('evento')
        local = request.POST.get('local')

        lista_eventos.append({
            'nome_evento': nome,
            'local_evento': local
        })

    return render(request, 'novo/novo.html')

def dashboard(request):
    return render(request, 'home/home.html', context={'eventos': lista_eventos})