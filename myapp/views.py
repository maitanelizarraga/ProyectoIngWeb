from django.shortcuts import render, get_object_or_404
from .models import TerminoGeneral, Subrama, Sugerencia
from django.http import HttpResponse, HttpResponseRedirect
from django.db.models import Q
from django.contrib import messages
from .forms import TerminoForm, SugerenciaForm


def index(request):
    ultimos_terminos = TerminoGeneral.objects.order_by('-created_at')[:5]
    context = {'ultimos_terminos': ultimos_terminos}
    return render(request, 'myapp/index.html', context)


def diccionario(request):
    consulta = request.GET.get('q', '').strip()
    rama_id = request.GET.get('rama', '')

    terminos = TerminoGeneral.objects.all()

    # NUEVO: filtrar por rama
    if rama_id:
        terminos = terminos.filter(subramas__id=rama_id)

    # Buscar por término o definición
    if consulta:
        terminos = terminos.filter(
            Q(termino__icontains=consulta) |
            Q(definicion__icontains=consulta)
        )

    terminos = list(terminos)

    # Ordenar alfabéticamente
    terminos.sort(key=lambda t: t.termino.casefold())

    # Agrupar los términos por su primera letra
    grupos = []
    for termino in terminos:
        letra = termino.termino[0].upper()

        if not grupos or grupos[-1]['letra'] != letra:
            grupos.append({
                'letra': letra,
                'terminos': []
            })

        grupos[-1]['terminos'].append(termino)

    context = {
        'grupos': grupos,
        'consulta': consulta,
        'ramas': Subrama.objects.all(),
    }

    return render(request, 'myapp/diccionario.html', context)


def detalle_termino(request, id_termino):
    termino = get_object_or_404(TerminoGeneral, pk=id_termino)
    return render(request, 'myapp/detalle_termino.html', {'termino': termino})


def portada(request):
    return render(request, 'myapp/index.html')


def inicio(request):
    ramas_publico = Subrama.objects.filter(rama__nombre='Derecho Público')
    ramas_privado = Subrama.objects.filter(rama__nombre='Derecho Privado')
    palabras = TerminoGeneral.objects.order_by('-created_at')[:5]
    context = {
        'ramas_publico': ramas_publico,
        'ramas_privado': ramas_privado,
        'palabras': palabras,
    }
    return render(request, 'myapp/inicio.html', context)

def addPalabra(request):
    """Formulario público: guarda como SUGERENCIA (pendiente de revisión)."""
    if request.method == 'POST':
        form = SugerenciaForm(request.POST)
        if form.is_valid():
            sugerencia = form.save(commit=False)
            sugerencia.save()
            form.save_m2m()  # imprescindible para guardar las subramas

            messages.success(
                request,
                '¡Gracias! Tu propuesta se ha enviado y será revisada.'
            )
            return HttpResponseRedirect('/diccionario/')
    else:
        form = SugerenciaForm()

    return render(request, 'myapp/addPalabra.html', {'form': form})

def galeria(request):
    return render(request, 'myapp/galeria.html')


def ramasDerecho(request):
    ramas_publico = Subrama.objects.filter(
        rama__nombre='Derecho Público')

    ramas_privado = Subrama.objects.filter(
        rama__nombre='Derecho Privado')

    context = {
        'ramas_publico': ramas_publico,
        'ramas_privado': ramas_privado,
    }

    return render(request, 'myapp/ramasDerecho.html', context)


def nuevas(request):
    ultimos_terminos = TerminoGeneral.objects.order_by('-created_at')[:5]

    context = {
        'ultimos_terminos': ultimos_terminos
    }

    return render(request, 'myapp/nuevas.html', context)