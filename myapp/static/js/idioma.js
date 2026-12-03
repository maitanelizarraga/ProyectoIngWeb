let botonEuskera = document.getElementById('btn-euskera');
let botonCastellano = document.getElementById('btn-castellano');

// Normaliza una letra: quita tildes/diacríticos y pasa a mayúscula.
const norm = s => (s || '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toUpperCase();

// Oculta las letras en las que no queda ningún término visible.
// claseOculta es la clase de los términos que no existen en ese idioma.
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

// Reagrupa los términos por la letra del idioma activo.
// letraAttr: 'letraEs' o 'letraEu' (corresponde a data-letra-es / data-letra-eu)
function reagrupar(letraAttr) {
    const contenedor = document.getElementById('lista-terminos');
    if (!contenedor) return;

    // 1. Recoger todos los <li> de todos los grupos
    const items = Array.from(contenedor.querySelectorAll('.grupo-letra li'));
    if (items.length === 0) return;

    // 2. Ordenar por la letra del idioma activo y luego alfabéticamente
    items.sort((a, b) => {
        const la = norm(a.dataset[letraAttr]);
        const lb = norm(b.dataset[letraAttr]);
        if (la !== lb) return la.localeCompare(lb, 'eu');
        const ta = a.querySelector('a').innerText.trim();
        const tb = b.querySelector('a').innerText.trim();
        return ta.localeCompare(tb, 'eu');
    });

    // 3. Agrupar por letra
    const grupos = {};
    items.forEach(li => {
        const letra = norm(li.dataset[letraAttr]) || '#';
        (grupos[letra] = grupos[letra] || []).push(li);
    });

    // 4. Reconstruir el DOM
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

let enDiccionario = document.getElementById('pagina-diccionario') !== null;
let enDetalle = document.getElementById('pagina-detalle') !== null;

// Solo en el diccionario y en la página de cada término se puede cambiar de idioma
if (!enDiccionario && !enDetalle) {
    botonEuskera.style.display = 'none';
} else {
    ocultarLetrasVacias('solo-eu');

    botonEuskera.addEventListener('click', function () {
        document.body.classList.add('euskera');
        botonEuskera.classList.add('activo');
        botonCastellano.classList.remove('activo');
        reagrupar('letraEu');
        ocultarLetrasVacias('solo-es');
    });

    botonCastellano.addEventListener('click', function () {
        document.body.classList.remove('euskera');
        botonCastellano.classList.add('activo');
        botonEuskera.classList.remove('activo');
        reagrupar('letraEs');
        ocultarLetrasVacias('solo-eu');
    });
}