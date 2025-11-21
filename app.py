from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def main():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/games')
def games():
    return render_template('games.html')

@app.route('/vars/<num>')
def routenumber(num):
    output = 'you chose the number ' + num + "!"
    return output

if __name__ == '__main__':
    app.run(debug=True)