# Jungly · Frontera Viva 0.8 — Sombras del Vado

Juego táctico de un jugador: una guerra autónoma, seis fortalezas y dos junglas. Elige Acechador, Vanguardia o Cazador y captura campamentos; tus soldados deciden el control territorial. Cada partida dura 3:15. Gana quien acumule mayor dominio. No hay micropagos ni ventajas permanentes de poder.

## Jugar
Abre index.html, también compatible con escritorio (pc.html es ahora la misma versión). Se conserva el reto diario y el mérito local de 0.7. En móvil usa un navegador normal, no el visor de archivos.
- Toca una presa o enemigo visible para atacarlo; toca suelo o arrastra para cambiar el rumbo.
- Cazar escoge una presa abordable según distancia, vida actual y daño estimado. Si no hay una presa razonable o tienes poca vida, busca refugio.
- Refugio regresa a una fortaleza aliada, que cura automáticamente.
- Las tropas toman fortalezas y las capturas cambian el frente. Los campamentos refuerzan las tropas, el Guardián facilita grandes ofensivas.
- Pausa detiene la simulación; salir de pestaña también pausa.
- Sonido opcional. Se conservan victorias, mérito, récord diario y rango.

## Cambios
Se recuperó la versión 0.7 privada del 3 de diciembre como base en lugar de perder sus tres roles, reto diario, dominio acumulado, caravanas y carrera local. El motor de 0.7 permanece byte a byte idéntico. La 0.8 redibuja el valle con terreno boscoso, puentes, relieve, sombras, fortalezas con varios niveles y estandartes; diferencia las siluetas de los tres roles, usa iconos vectoriales originales y un HUD legible para móvil y escritorio. La recomendación inicial es contextual y no fuerza al jugador a atacar un objetivo peligroso, ni compra mejoras automáticamente. Los efectos de enemigos fuera de visión ya no revelan su ubicación; no cambia el modelo estratégico de visión del motor. El juego es autocontenido y sin dependencias.

## Fuentes
- engine-v08.js, ui-v08.js y shell-v08.html.
- python3 build-v08.py reproduce index.html y pc.html.
- node mechanics-v08.cjs ejecuta diez pruebas dirigidas.
- QA-v08.md detalla pruebas y límites. Las fuentes y pruebas anteriores se conservan en el repositorio y su historial.
