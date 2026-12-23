# QA 0.8
- 10/10 pruebas dirigidas de combate, neutralidad, respawn, torres, capturas, Guardián y tiempo final.
- 28 partidas completas (7 políticas × 4 semillas), comparadas paso a paso con 0.7 mediante resultado, puntuación y estado de héroes finales. Motor idéntico a 0.7. Las simulaciones preservan su balance y no miden satisfacción humana.
- Navegador Chromium: 320×568, 393×852, 844×390 y 1280×900. Selección de rol, pausa, recomendación, toques reales de mapa en los tres tamaños móviles, combate, refugio, final real tras avanzar la simulación, mérito e historial tras recarga. Verificación separada de estado de poca salud: Cazar cambia a Refugio. Cero errores JS registrados.
- Capturas de cover, mapa y resultado revisadas. No se ha comprobado iPhone físico ni rendimiento real de GPU, ni una partida manual competitiva.
- El simulador antiguo ya mostraba una ventaja de política centrada en objetivos sobre farmear sin intervenir; se preserva el equilibrio para aislar esta mejora gráfica y de entrada. Una futura revisión debería medir decisiones y agencia, no añadir menús o poder permanente.
