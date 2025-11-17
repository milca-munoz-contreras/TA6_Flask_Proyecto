from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    result = None
    errors = []
    if request.method == "POST":
        try:
            nota1 = float(request.form.get("nota1", "0").strip())
            nota2 = float(request.form.get("nota2", "0").strip())
            nota3 = float(request.form.get("nota3", "0").strip())
            asistencia = float(request.form.get("asistencia", "0").strip())
        except ValueError:
            errors.append("Todos los campos deben ser numéricos.")
            return render_template("ejercicio1.html", result=result, errors=errors)

        # Validaciones
        if not (10 <= nota1 <= 70): errors.append("La Nota 1 debe estar entre 10 y 70.")
        if not (10 <= nota2 <= 70): errors.append("La Nota 2 debe estar entre 10 y 70.")
        if not (10 <= nota3 <= 70): errors.append("La Nota 3 debe estar entre 10 y 70.")
        if not (0 <= asistencia <= 100): errors.append("La Asistencia debe estar entre 0 y 100.")

        if not errors:
            promedio = round((nota1 + nota2 + nota3) / 3, 2)
            estado = "Aprobado" if (promedio >= 40 and asistencia >= 75) else "Reprobado"
            result = {"promedio": promedio, "estado": estado, "asistencia": asistencia}
    return render_template("ejercicio1.html", result=result, errors=errors)

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    result = None
    errors = []
    if request.method == "POST":
        n1 = request.form.get("nombre1", "").strip()
        n2 = request.form.get("nombre2", "").strip()
        n3 = request.form.get("nombre3", "").strip()
        if not n1 or not n2 or not n3:
            errors.append("Debe ingresar los tres nombres.")
        else:
            # Verificar que sean distintos (insensible a mayúsculas/minúsculas y espacios)
            lowered = [n.strip().lower() for n in [n1, n2, n3]]
            if len(set(lowered)) < 3:
                errors.append("Los tres nombres deben ser diferentes.")
        if not errors:
            nombres = [n1, n2, n3]
            mayor = max(nombres, key=lambda x: len(x))
            result = {"nombre": mayor, "caracteres": len(mayor)}
    return render_template("ejercicio2.html", result=result, errors=errors)

if __name__ == "__main__":
    app.run(debug=True)
