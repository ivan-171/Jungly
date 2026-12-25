# QA 1.0 — Las Tres Marcas

- 10/10 pruebas dirigidas de combate, captura, supervivencia, Guardián y tiempo final del motor original, sin alterar engine-v08.js.
- Chromium en cuatro tamaños (320×568, 393×852, 844×390 y 1280×900): inicio, selección de héroe, pausa/reanudar, acciones contextual y refugio, objetivo visible en vivo, final y mérito. Fuente Cinzel y Barlow embebidas localmente; sin peticiones externas.
- Campaña: progreso guardado entre partidas, recarga tras primera jornada, segunda y tercera completadas, campaña finaliza y el reto diario permanece independiente. Se usa una partida sintética previa con mérito, récord y victorias que se conservan; no se ha leído un guardado real del jugador.
- Ambas entradas index.html y pc.html se generan del mismo código y son idénticas. No probado en iPhone físico.

Ejecutar python build-v10.py, node mechanics-v08.cjs y los dos scripts Python de QA (qa-ui-v10.py y qa-campaign-v10.py) contra un servidor HTTP local en puerto 8765, con CHROMIUM_PATH opcional.
