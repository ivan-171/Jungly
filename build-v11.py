from pathlib import Path
p=Path(__file__).resolve().parent
html=(p/'shell-v11.html').read_text().replace('/*ENGINE*/',(p/'engine-v08.js').read_text()).replace('/*UI*/',(p/'ui-v11.js').read_text())
for name in ['index.html','pc.html']:(p/name).write_text(html)
