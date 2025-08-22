from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/bandas_e_artistas')
def bandas_e_artistas():
    return render_template('subpaginas/bandas_e_artistas.html')
@app.route('/lancamentos')
def lancamentos():
    return render_template('subpaginas/lancamentos.html')
@app.route('/seja_um_revendedor')
def revendedor():
    return render_template('subpaginas/revendedor.html')
@app.route('/ofertas')
def ofertas():
    return render_template('subpaginas/ofertas.html')

if __name__ == "__main__":
    app.run(debug=True)