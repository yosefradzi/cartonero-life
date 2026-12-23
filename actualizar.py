"""Sube una versión nueva: python3 actualizar.py 0.8 "Cambio uno" "Cambio dos"
Toma los dos zips de la carpeta build del juego, crea la versión en GitHub, actualiza la página y la publica."""
import datetime, json, pathlib, shutil, subprocess, sys, tempfile
D = pathlib.Path(__file__).parent.resolve(); B = pathlib.Path.home() / "Desarrollo/cartonero-life-unity/build"; REPO = "yosefradzi/cartonero-life"
MES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
def run(*a): print("$", *a[:4]); subprocess.run(a, cwd=D, check=True)
if len(sys.argv) < 3: sys.exit(__doc__)
v, cambios = sys.argv[1], sys.argv[2:]; J = D / "versiones.json"; L = json.loads(J.read_text())
if any(x["v"] == v for x in L): sys.exit(f"La versión {v} ya existe.")
Z = {"Windows": B / "Cartonero Life - Windows.zip", "Mac": B / "Cartonero Life - Mac.zip"}
for z in Z.values(): run("unzip", "-tqq", str(z))
h = datetime.date.today(); mb = {k: round(z.stat().st_size / 1e6) for k, z in Z.items()}
with tempfile.TemporaryDirectory() as t:
    fs = [shutil.copy(z, f"{t}/CartoneroLife-{k}.zip") for k, z in Z.items()]
    run("gh", "release", "create", f"v{v}", *fs, "-R", REPO, "--title", f"Versión {v}", "--notes", "\n".join("- " + c for c in cambios))
L.insert(0, {"v": v, "fecha": f"{h.day} de {MES[h.month - 1]} de {h.year}", "mac": mb["Mac"], "win": mb["Windows"], "cambios": cambios})
J.write_text(json.dumps(L, ensure_ascii=False, indent=2) + "\n"); run(sys.executable, "armar.py")
run("git", "add", "versiones.json", "index.html"); run("git", "commit", "-qm", f"Versión {v}"); run("git", "push", "-q")
print(f"Listo: https://yosefradzi.github.io/cartonero-life/ (tarda un minuto en verse)")
