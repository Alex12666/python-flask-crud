from flask import Flask



app = Flask(__name__)


@app.route('/')

def index():
    return "HEllo mundo"


@app.route("/name")

def routa2():
    return "segunda rotas"



if __name__ == "__main__":
   
   app.run(debug=True)




