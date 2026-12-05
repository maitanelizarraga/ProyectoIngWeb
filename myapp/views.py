from django.shortcuts import render, get_object_or_404
from .models import TerminoGeneral, Subrama, Sugerencia
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.db.models import Q
from django.contrib import messages
from django.urls import reverse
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
            Q(definicion__icontains=consulta) |
            Q(termino_eu__icontains=consulta) |
            Q(definicion_eu__icontains=consulta)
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

    # ── Términos relacionados (castellano) enlazados ──
    relacionados_enlazados = []
    if termino.relacionados:
        nombres = [n.strip() for n in termino.relacionados.split(',') if n.strip()]
        for nombre in nombres:
            coincidencia = TerminoGeneral.objects.filter(
                termino__iexact=nombre
            ).first()
            relacionados_enlazados.append({
                'nombre': nombre,
                'url': reverse('detalle_termino', args=[coincidencia.id]) if coincidencia else None,
            })

    # ── Términos relacionados (euskera) enlazados ──
    relacionados_eu_enlazados = []
    if termino.relacionados_eu:
        nombres_eu = [n.strip() for n in termino.relacionados_eu.split(',') if n.strip()]
        for nombre in nombres_eu:
            coincidencia = TerminoGeneral.objects.filter(
                termino_eu__iexact=nombre
            ).first()
            relacionados_eu_enlazados.append({
                'nombre': nombre,
                'url': reverse('detalle_termino', args=[coincidencia.id]) if coincidencia else None,
            })

    context = {
        'termino': termino,
        'relacionados_enlazados': relacionados_enlazados,
        'relacionados_eu_enlazados': relacionados_eu_enlazados,
    }
    return render(request, 'myapp/detalle_termino.html', context)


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


def sugerencias(request):
    lista = Sugerencia.objects.all()
    return render(request, 'myapp/sugerencias.html', {'sugerencias': lista})


def editar_sugerencia(request, id_sugerencia):
    sugerencia = get_object_or_404(Sugerencia, pk=id_sugerencia)

    if request.method == 'POST':
        form = SugerenciaForm(request.POST, instance=sugerencia)  # para indicar que hay que modificar la existente
        if form.is_valid():
            form.save()
            messages.success(request, 'La sugerencia se ha modificado correctamente.')
            return HttpResponseRedirect('/sugerencias/')
    else:
        form = SugerenciaForm(instance=sugerencia)

    return render(request, 'myapp/editar_sugerencia.html', {'form': form})


def eliminar_sugerencia(request, id_sugerencia):
    sugerencia = get_object_or_404(Sugerencia, pk=id_sugerencia)

    if request.method == 'POST':
        sugerencia.delete()
        messages.success(request, 'La sugerencia se ha eliminado.')
        return HttpResponseRedirect('/sugerencias/')

    return render(request, 'myapp/eliminar_sugerencia.html', {'sugerencia': sugerencia})


def existe_en_diccionario(palabra):
    # También detecta las parejas tipo "Abogado / Abogada" o "Socio o socia"
    return TerminoGeneral.objects.filter(
        Q(termino__iexact=palabra) |
        Q(termino__istartswith=palabra + ' /') |
        Q(termino__istartswith=palabra + ' o ')
    ).exists()


def comprobar_palabra(request):
    palabra = request.GET.get('q', '').strip()

    return JsonResponse({
        'en_diccionario': existe_en_diccionario(palabra),
        'en_sugerencias': Sugerencia.objects.filter(termino__iexact=palabra).exists(),
    })


def enviar_sugerencia(request):
    if request.method != 'POST':
        return JsonResponse({'ok': False, 'mensaje': 'Petición no válida.'})

    form = SugerenciaForm(request.POST)

    if not form.is_valid():
        return JsonResponse({
            'ok': False,
            'mensaje': 'Revisa el formulario: falta algún dato obligatorio.',
        })

    palabra = form.cleaned_data['termino']
    if existe_en_diccionario(palabra):
        return JsonResponse({
            'ok': False,
            'mensaje': 'Esta palabra ya está en el diccionario, no hace falta sugerirla.',
        })

    sugerencia = form.save(commit=False)
    sugerencia.save()
    form.save_m2m()

    return JsonResponse({
        'ok': True,
        'mensaje': '¡Gracias! Tu propuesta se ha enviado y será revisada.',
    })