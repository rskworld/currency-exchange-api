from flask import Flask, render_template, request, jsonify
import requests
import os
from datetime import datetime, timedelta
from functools import lru_cache
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-key-123')
EXCHANGE_RATE_API_KEY = os.getenv('EXCHANGE_RATE_API_KEY')
BASE_URL = 'https://v6.exchangerate-api.com/v6'

# Cache for storing exchange rates (in-memory cache for demo)
@lru_cache(maxsize=128)
def get_exchange_rate(base_currency, target_currency):
    """Get exchange rate between two currencies with caching"""
    if not EXCHANGE_RATE_API_KEY:
        return None
        
    try:
        url = f"{BASE_URL}/{EXCHANGE_RATE_API_KEY}/pair/{base_currency}/{target_currency}"
        response = requests.get(url)
        data = response.json()
        return data.get('conversion_rate')
    except Exception as e:
        print(f"Error fetching exchange rate: {e}")
        return None

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    """API endpoint for currency conversion"""
    try:
        data = request.get_json()
        amount = float(data.get('amount', 1))
        from_currency = data.get('from_currency', 'USD').upper()
        to_currency = data.get('to_currency', 'EUR').upper()
        
        rate = get_exchange_rate(from_currency, to_currency)
        if rate is None:
            return jsonify({
                'success': False,
                'error': 'Failed to get exchange rate. Please try again later.'
            }), 400
            
        converted_amount = round(amount * rate, 4)
        
        return jsonify({
            'success': True,
            'from_currency': from_currency,
            'to_currency': to_currency,
            'amount': amount,
            'converted_amount': converted_amount,
            'rate': rate,
            'last_updated': datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/historical')
def historical_rates():
    """Get historical exchange rates (last 30 days)"""
    # This is a simplified version. In production, you'd want to use a proper API endpoint
    # that supports historical data, like ExchangeRate-API's historical endpoint
    return jsonify({
        'success': False,
        'message': 'Historical data endpoint not implemented in this demo',
        'note': 'In a production environment, this would return historical exchange rate data'
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
