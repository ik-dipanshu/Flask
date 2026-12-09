from flask import Flask, render_template, request


app = Flask(__name__)


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return 'This is the about page.'

@app.route('/contact')
def contact(): 
    return 'This is the contact page.'


@app.route('/form', methods=['GET', 'POST'] )
def form(): 
    if request.method == 'POST':
        # Handle form submission
        name = request.form.get('name')
        return f'Thank you, {name}! We will contact you .'
        
    return render_template('form.html')

@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        name = request.form.get('name')
        return f'Thank you, {name}! We will contact you.'
    return render_template('form.html')

#variable rule
@app.route('/index/<int:score>')
def result(score):
    res = ""
    if score > 90:
        res = "PASS"
    else:
        res = "FAIL"
    return render_template('result.html', result=res)

@app.route('/succesresult/<int:score>')
def succesresult(score):
    res = ""
    if score > 90:
        res = "PASS"
    else:
        res = "FAIL"
    exp ={'score': score, 'result': res}
    
    return render_template('succesresult.html', result=exp)
    




if __name__ == '__main__':
    app.run(debug=True) 