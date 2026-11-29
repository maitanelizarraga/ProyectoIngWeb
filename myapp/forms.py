from django.forms import ModelForm
from .models import TerminoGeneral, Sugerencia


class TerminoForm(ModelForm):
    class Meta:
        model = TerminoGeneral
        fields = ['termino', 'definicion', 'subramas', 'fuente']


class SugerenciaForm(ModelForm):
    """Formulario público para proponer un término.
    Se guarda como Sugerencia (pendiente de revisión),
    NO como TerminoGeneral.
    """

    class Meta:
        model = Sugerencia
        fields = ['termino', 'definicion', 'subramas', 'fuente']
        labels = {
            'termino': 'Palabra *',
            'definicion': 'Explicación fácil',
            'subramas': 'Rama o ramas del Derecho',
            'fuente': 'Fuente',
        }
        help_texts = {
            'subramas': 'Puedes elegir varias: mantén pulsada la tecla Ctrl y haz clic.',
        }