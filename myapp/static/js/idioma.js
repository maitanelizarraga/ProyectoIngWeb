let botonEuskera = document.getElementById('btn-euskera');
let botonCastellano = document.getElementById('btn-castellano');

// Normaliza una letra: quita tildes/diacríticos y pasa a mayúscula.
const norm = s => (s || '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toUpperCase();

// Traduce los textos de la portada (index.html).
function aplicarIdiomaIndex(idioma) {
    const textosEs = document.querySelectorAll('.texto-es');
    const textosEu = document.querySelectorAll('.texto-eu');

    if (idioma === 'eu') {
        textosEs.forEach(el => { el.style.display = 'none'; });
        textosEu.forEach(el => { el.style.display = ''; });
    } else {
        textosEs.forEach(el => { el.style.display = ''; });
        textosEu.forEach(el => { el.style.display = 'none'; });
    }
}

function ocultarLetrasVacias(claseOculta) {
    let grupos = document.querySelectorAll('.grupo-letra');

    for (let i = 0; i < grupos.length; i++) {
        let terminos = grupos[i].getElementsByTagName('li');
        let hayVisibles = false;

        for (let j = 0; j < terminos.length; j++) {
            if (!terminos[j].classList.contains(claseOculta)) {
                hayVisibles = true;
            }
        }

        if (hayVisibles) {
            grupos[i].style.display = '';
        } else {
            grupos[i].style.display = 'none';
        }
    }
}

function reagrupar(letraAttr) {
    const contenedor = document.getElementById('lista-terminos');
    if (!contenedor) return;

    const items = Array.from(contenedor.querySelectorAll('.grupo-letra li'));
    if (items.length === 0) return;

    items.sort((a, b) => {
        const la = norm(a.dataset[letraAttr]);
        const lb = norm(b.dataset[letraAttr]);
        if (la !== lb) return la.localeCompare(lb, 'eu');
        const enlaceA = a.querySelector('a');
        const enlaceB = b.querySelector('a');
        const ta = enlaceA ? enlaceA.innerText.trim() : '';
        const tb = enlaceB ? enlaceB.innerText.trim() : '';
        return ta.localeCompare(tb, 'eu');
    });

    const grupos = {};
    items.forEach(li => {
        const letra = norm(li.dataset[letraAttr]) || '#';
        (grupos[letra] = grupos[letra] || []).push(li);
    });

    contenedor.innerHTML = '';
    Object.keys(grupos).sort((a, b) => a.localeCompare(b, 'eu')).forEach(letra => {
        const div = document.createElement('div');
        div.className = 'grupo-letra';

        const h2 = document.createElement('h2');
        h2.className = 'letra-diccionario';
        h2.textContent = letra;
        div.appendChild(h2);

        const ul = document.createElement('ul');
        grupos[letra].forEach(li => ul.appendChild(li));
        div.appendChild(ul);

        contenedor.appendChild(div);
    });
}

// Protección por si base.html no tiene los botones
if (!botonEuskera || !botonCastellano) {
    // No hay botones de idioma en esta página, no hacemos nada
} else {

    let enDiccionario = document.getElementById('pagina-diccionario') !== null;
    let enDetalle = document.getElementById('pagina-detalle') !== null;
    let enIndex = document.querySelector('[data-pagina="index"]') !== null;

    if (!enDiccionario && !enDetalle && !enIndex) {
        // Páginas no bilingües: ocultar ambos botones
        botonEuskera.style.display = 'none';
        botonCastellano.style.display = 'none';
    } else if (enIndex) {
        // Portada: solo traducimos textos
        // Estado inicial: castellano
        aplicarIdiomaIndex('es');

        botonEuskera.addEventListener('click', function () {
            document.body.classList.add('euskera');
            document.documentElement.lang = 'eu';
            botonEuskera.classList.add('activo');
            botonCastellano.classList.remove('activo');
            aplicarIdiomaIndex('eu');
        });

        botonCastellano.addEventListener('click', function () {
            document.body.classList.remove('euskera');
            document.documentElement.lang = 'es';
            botonCastellano.classList.add('activo');
            botonEuskera.classList.remove('activo');
            aplicarIdiomaIndex('es');
        });
    } else {
        // Diccionario o detalle
        ocultarLetrasVacias('solo-eu');

        botonEuskera.addEventListener('click', function () {
            document.body.classList.add('euskera');
            document.documentElement.lang = 'eu';
            botonEuskera.classList.add('activo');
            botonCastellano.classList.remove('activo');
            reagrupar('letraEu');
            ocultarLetrasVacias('solo-es');
        });

        botonCastellano.addEventListener('click', function () {
            document.body.classList.remove('euskera');
            document.documentElement.lang = 'es';
            botonCastellano.classList.add('activo');
            botonEuskera.classList.remove('activo');
            reagrupar('letraEs');
            ocultarLetrasVacias('solo-eu');
        });
    }
}