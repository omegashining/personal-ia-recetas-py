import os
from flask import Flask, jsonify, request, render_template
import requests
from dotenv import load_dotenv


load_dotenv()


app = Flask(__name__)


API_KEY = os.getenv("SPOONACULAR_API_KEY")


# Ruta principal: Muestra el botón y la caja de búsqueda
@app.route('/')
def index():
    return render_template('index.html')


# Ruta de la API: Ahora procesa la búsqueda
@app.route('/buscar', methods=['GET'])
def buscar_recetas():
    query = request.args.get('q', 'mexican')
    url = f"https://api.spoonacular.com/recipes/complexSearch"
    params = {
        "query": query,
        "apiKey": API_KEY,
        "addRecipeInformation": True,
        "number": 2
    }
   
    response = requests.get(url, params=params)
    data = response.json()
   
    resultados = []
    for receta in data.get('results', []):
        resultados.append({
            "titulo": receta.get('title'),
            "imagen": receta.get('image'),
            "descripcion": receta.get('summary')
        })
    print(resultados)
   
    # Enviamos los datos al archivo HTML para que se vean bonitos
    return render_template('index.html', recetas=resultados, busqueda=query)


if __name__ == '__main__':
    app.run(debug=True)