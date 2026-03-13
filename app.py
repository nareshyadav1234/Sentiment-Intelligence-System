from flask import Flask, render_template, request
import pickle

app = Flask(__name__, template_folder='template')

# AI Model load kar rahe hain
try:
    with open('model/sentiment_model.pkl', 'rb') as f:
        sentiment_engine = pickle.load(f)
    with open('model/vectorizer.pkl', 'rb') as f:
        text_transformer = pickle.load(f)
except FileNotFoundError:
    print("Warning: Model files not found!")

@app.route('/', methods=['GET', 'POST'])
def index():
    analysis_result = ""
    
    if request.method == 'POST':
        raw_text = request.form.get('review_text')
        
        if raw_text:
            processed_data = text_transformer.transform([raw_text])
            prediction = sentiment_engine.predict(processed_data)[0]
            
           
            analysis_result = str(prediction).lower().strip()
            
    return render_template('template.html', result=analysis_result)

if __name__ == '__main__':
    app.run(debug=True)