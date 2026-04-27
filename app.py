from flask import Flask, render_template, request
from checker import check_interactions

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    
    if request.method == 'POST':
        drug1 = request.form.get('drug1', '').strip()
        drug2 = request.form.get('drug2', '').strip()
        
        if drug1 and drug2:
            result = check_interactions(drug1, drug2)
            if not result['drug1']['data'] or not result['drug2']['data']:
                error = "One or both drugs not found. Please check the spelling!"
        else:
            error = "Please enter both drug names!"
    
    return render_template('index.html', result=result, error=error)

if __name__ == '__main__':
    app.run(debug=True)