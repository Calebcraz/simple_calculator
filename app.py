from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculator():
    result = ''
    expression = ''
    if request.method == 'POST':
        try:
            expression = request.form['expression']
            # Evaluate expression safely, you may want to improve security here
            result = eval(expression)
        except Exception:
            result = 'Error'
    return render_template('calculator.html', result=result, expression=expression)

if __name__ == '__main__':
    app.run(debug=True)
