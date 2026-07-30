from flask import Flask, render_template, request

app = Flask(__name__, template_folder='app/templates')

@app.route("/", methods = ['GET', 'POST'])
def hello_world():
    return render_template('index.html')


if __name__ == '__main__':
    app.run(host = '0.0.0.0', port= 5555, debug = True)