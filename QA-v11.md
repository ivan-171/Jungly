# QA 1.1 — El atlas de guerra
- 10/10 pruebas dirigidas del motor de combate original, que no cambia.
- 4/4 pruebas de interfaz en Chromium: 320×568, 393×852, 844×390 y 1280×900. Inicio, rol, acciones, pausa, resultado y guardado.
- 4/4 pruebas de campaña y guardado anterior sintético; el reto diario independiente continúa.
- 4/4 pruebas del atlas, con tres marcas consecutivas: nombre y dibujo visible distintos, progresión y final guardados; los botones y retratos del menú son visibles sin deslizar y alcanzan 44px de altura en las cuatro resoluciones.
- Inspección de capturas reales: portada en móvil y escritorio, horizontal corregida tras detectar desplazamiento vertical, y tres biomas durante el combate.
- No se han cambiado geometría, reglas, IA ni el esquema de guardado. No probado en un iPhone físico.

Ejecutar python build-v11.py y node mechanics-v08.cjs. Con el servidor HTTP local en 8765, ejecutar qa-ui-v10.py, qa-campaign-v10.py y qa-regions-v11.py con CHROMIUM_PATH opcional.
