# Jungly · Frontera Viva 1.2 — La última bandera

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

## 0.9 — Diseño de interfaz
No se trata de añadir decoración a un dashboard: el menú es una selección de héroes con retratos propios y una única ficha principal. El HUD superior muestra solo reloj, dominio y territorio; la vida, el nivel y los controles quedan juntos al alcance del pulgar. Acciones circulares, con iconos y texto breve, estado de pulsación y diferencia visual entre acción principal y secundaria. No se altera el motor ni los guardados. En escritorio se añaden atajos Esc (pausa), F (cazar), R (refugio) y M (sonido).

Referencias de diseño consultadas:
- Riot Games, [Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/): jerarquía, siluetas y reducción de ruido visual.
- Unity, [Video Game UI Basics](https://unity.com/blog/video-game-ui-ux-basics): información de juego primero, acción reconocible, detalle contextual.
- Apple, [Game controls](https://developer.apple.com/design/human-interface-guidelines/game-controls): entrada propia de cada dispositivo y controles táctiles claros.
- [Wild Rift Champion Select](https://wildrift.leagueoflegends.com/en-us/news/game-updates/wild-rift-patch-notes-7-2/): selección con personalidad visual y presentación del campeón. Arte original, no copiado.

## Fuentes
- engine-v08.js, ui-v09.js y shell-v09.html.
- python3 build-v09.py reproduce index.html y pc.html.
- node mechanics-v08.cjs ejecuta diez pruebas dirigidas.
- QA-v09.md detalla pruebas y límites. Las fuentes y pruebas anteriores se conservan en el repositorio y su historial.

## 1.0 — Las Tres Marcas
- Campaña de tres escaramuzas en el valle con distinta semilla y distribución real de campamentos. Puedes elegir otro héroe antes de la siguiente partida y continuar la campaña tras cerrar y volver a abrir. Se guarda entre batallas, no a mitad de batalla.
- Gana la expedición con más victorias que derrotas; empate = armisticio. Conserva mérito, victorias, récord diario y campañas ganadas por separado. Sin ventajas permanentes de poder.
- En partida se ve el progreso real del objetivo de cada rol: campamentos, bajas de tropas o Guardián. Se llena al realizar las acciones; la recompensa original de mérito se mantiene.
- Tipografía de aventura Cinzel y cifras Barlow Condensed incluidas dentro del HTML bajo SIL OFL (licencias adjuntas). Escaramuza y reto diario siguen accesibles. Motor 0.8 intacto.
- Fuentes: shell-v10.html, ui-v10.js, engine-v08.js. Ejecuta build-v10.py para regenerar index.html y pc.html. QA-v10.md contiene las pruebas.

## 1.1 — El atlas de guerra
En campaña recorres el Bosque del Vado, la Marca Otoñal y el Paso de la Escarcha, cada uno con vegetación, suelo y agua propios. La geometría táctica sigue siendo la misma; cambian las semillas que determinan los campamentos. La portada dirige la mirada al héroe elegido y la campaña, con objetivos y acciones legibles en móvil y escritorio.
- Fuente: shell-v11.html, ui-v11.js, engine-v08.js.
- Reproducir: python build-v11.py.
- Pruebas: QA-v11.md.

## 1.2 — La última bandera
Conquistar las seis fortalezas acaba la batalla inmediatamente para cualquiera de los bandos. Si al llegar a 3:15 no hay conquista total, gana el mayor dominio acumulado (empate si la diferencia es menor de 0,5). La portada y el HUD se replantearon desde una hoja de estilo nueva, eliminando el estilo verdoso y los recuadros de versiones previas. El mapa señala Alba en azul y Ceniza en rojo.
- Reproducir: python build-v12.py.
- Motor: engine-v12.js. Fuentes anteriores conservadas.
- Pruebas: QA-v12.md.
