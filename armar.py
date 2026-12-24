"""Arma index.html con plantilla.html y versiones.json."""
import html, json, pathlib
D = pathlib.Path(__file__).parent; L = json.loads((D / "versiones.json").read_text()); u = L[0]; e = html.escape
R = "https://github.com/yosefradzi/cartonero-life/releases/latest/download/"
bot = (f'<div class="bajar"><a class="b win" href="{R}Instalar-Cartonero-Life.exe"><b>Bajar para Windows</b><span>10 u 11, 64 bits. {u["win"]} MB</span></a>'
       f'<a class="b" href="{R}Cartonero-Life.dmg"><b>Mac con chip Apple</b><span>M1 o más nuevo. {u["mac"]} MB</span></a>'
       f'<a class="b" href="{R}Cartonero-Life-Intel.dmg"><b>Mac con Intel</b><span>Las de 2020 o antes. {u["intel"]} MB</span></a></div>')
nov = "".join(f'<article><h3>Versión {e(x["v"])}</h3><time>{e(x["fecha"])}</time><ul>' + "".join(f"<li>{e(c)}</li>" for c in x["cambios"]) + "</ul></article>" for x in L)
t = (D / "plantilla.html").read_text()
for k, v in {"BOTONES": bot, "NOVEDADES": nov, "V": e(u["v"]), "FECHA": e(u["fecha"])}.items(): t = t.replace("{{" + k + "}}", v)
assert "{{" not in t; (D / "index.html").write_text(t)
