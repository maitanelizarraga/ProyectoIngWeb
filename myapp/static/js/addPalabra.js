let formulario = document.querySelector('.formulario');
let campoPalabra = document.getElementById('id_termino');
let aviso = document.getElementById('aviso-palabra');
let mensajeEnvio = document.getElementById('mensaje-envio');

// 1) Aviso mientras se escribe la palabra
campoPalabra.addEventListener('input', function () {
    let palabra = campoPalabra.value.trim();

    if (palabra === '') {
        aviso.textContent = '';
        return;
    }

    fetch('/comprobar-palabra/?q=' + encodeURIComponent(palabra))
        .then(response => response.json())
        .then(datos => {
            // Si mientras tanto la persona ha seguido escribiendo, ignoramos esta respuesta
            if (campoPalabra.value.trim() !== palabra) {
                return;
            }

            if (datos.en_diccionario) {
                aviso.textContent = 'Esta palabra ya está en el diccionario.';
            } else if (datos.en_sugerencias) {
                aviso.textContent = 'Esta palabra ya ha sido sugerida y está pendiente de revisión.';
            } else {
                aviso.textContent = '';
            }
        });
});

// 2) Enviar la sugerencia sin recargar la página
formulario.addEventListener('submit', function (event) {
    event.preventDefault();

    fetch('/enviar-sugerencia/', {
        method: 'POST',
        body: new FormData(formulario)
    })
        .then(response => response.json())
        .then(datos => {
            mensajeEnvio.textContent = datos.mensaje;

            if (datos.ok) {
                mensajeEnvio.className = 'mensaje-envio mensaje-envio--ok';
                formulario.reset();
                aviso.textContent = '';
            } else {
                mensajeEnvio.className = 'mensaje-envio mensaje-envio--error';
            }
        })
        .catch(() => {
            mensajeEnvio.textContent = 'No se ha podido enviar. Inténtalo de nuevo.';
            mensajeEnvio.className = 'mensaje-envio mensaje-envio--error';
        });
});