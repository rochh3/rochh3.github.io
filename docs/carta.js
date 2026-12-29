// De día o de noche según el sol de Alicante. El botón lo cambia y se recuerda durante la visita.
(() => {
  const LAT = 38.345, LON = -0.481, RAD = Math.PI / 180;
  // Altura del sol (aproximación de baja precisión, error de menos de un grado).
  const alturaSol = (f) => {
    const d = f / 864e5 - 10957.5;
    const g = (357.529 + 0.98560028 * d) * RAD;
    const l = (280.459 + 0.98564736 * d + 1.915 * Math.sin(g) + 0.02 * Math.sin(2 * g)) * RAD;
    const e = 23.439 * RAD;
    const ra = Math.atan2(Math.cos(e) * Math.sin(l), Math.cos(l));
    const dec = Math.asin(Math.sin(e) * Math.sin(l));
    const h = (280.46062 + 360.98564737 * d + LON) * RAD - ra;
    return Math.asin(Math.sin(LAT * RAD) * Math.sin(dec) + Math.cos(LAT * RAD) * Math.cos(dec) * Math.cos(h)) / RAD;
  };
  const raiz = document.documentElement;
  let turno = alturaSol(Date.now()) < -0.8 ? 'noche' : 'dia';
  try { turno = sessionStorage.getItem('turno') ?? turno; } catch {}
  raiz.dataset.turno = turno;

  addEventListener('DOMContentLoaded', () => {
    const boton = document.getElementById('turno');
    const pintar = () => { boton.firstElementChild.textContent = raiz.dataset.turno === 'noche' ? boton.dataset.dia : boton.dataset.noche; };
    boton.addEventListener('click', () => {
      raiz.dataset.turno = raiz.dataset.turno === 'noche' ? 'dia' : 'noche';
      try { sessionStorage.setItem('turno', raiz.dataset.turno); } catch {}
      pintar();
    });
    pintar();

    // Posición real del cursor sobre la carta, como en una mesa de navegación.
    const carta = document.querySelector('.carta');
    const sal = document.getElementById('posicion');
    const grados = (v, n, pos, neg) => {
      const m = Math.round(Math.abs(v) * 600) / 10;
      return `${String(Math.floor(m / 60)).padStart(n, '0')}° ${(m % 60).toFixed(1).padStart(4, '0')}′ ${v < 0 ? neg : pos}`;
    };
    const situar = (lat, lon) => { sal.textContent = `${grados(lat, 2, 'N', 'S')}   ${grados(lon, 3, 'E', 'W')}`; };
    situar(LAT, LON);
    const K = 0.34, KX = K / Math.cos(38.3 * RAD);
    document.querySelector('.portada').addEventListener('pointermove', (ev) => {
      const r = carta.getBoundingClientRect();
      situar(38.46 - ((ev.clientY - r.top) / r.height) * K, -0.66 + ((ev.clientX - r.left) / r.height) * KX);
    });
  });
})();
