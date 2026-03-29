from flask import Flask, render_template, request
import requests
from models import NewsArticle

app = Flask(__name__)

# Get a free key at newsapi.org or use this placeholder
API_KEY = 'd9b13b4e2bea4521a15d38bcaf774f1c' 

@app.route('/')
def home():
    category = request.args.get('category', 'general')
    url = f'https://newsapi.org/v2/top-headlines?country=us&category={category}&apiKey={API_KEY}'
    
    articles_list = []
    try:
        response = requests.get(url)
        data = response.json()
        
        if data.get('status') == 'ok':
            for item in data['articles'][:9]: # Get top 9 articles
                news = NewsArticle(item['title'], item['description'], item['url'])
                news.clean_data()
                articles_list.append(news)
    except Exception as e:
        print(f"Error: {e}") # Unit 2: Exception Handling

    return render_template('index.html', articles=articles_list, category=category)

if __name__ == '__main__':
    app.run(debug=True)