from flask import Flask, render_template, jsonify, request
import random
from datetime import datetime, timedelta

app = Flask(__name__)

BASE_PRICES = {
    'EURUSD': 1.08640,
    'GBPUSD': 1.29420,
    'USDJPY': 153.250,
    'BTCUSD': 96420.0
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/candles')
def get_candles():
    pair = request.args.get('pair', 'EURUSD')
    base = BASE_PRICES.get(pair, 1.08640)
    
    candles = []
    current_price = base
    now = datetime.now()
    
    # Генерируем историю из 40 свечей
    for i in range(40, -1, -1):
        step = 0.00025 if 'JPY' not in pair and 'BTC' not in pair else (0.05 if 'JPY' in pair else 45.0)
        delta = (random.random() - 0.49) * step
        
        c_open = current_price
        c_close = c_open + delta
        c_high = max(c_open, c_close) + random.random() * (step * 0.7)
        c_low = min(c_open, c_close) - random.random() * (step * 0.7)
        c_time = (now - timedelta(minutes=i)).strftime("%H:%M")
        
        candles.append({
            'open': round(c_open, 5 if 'BTC' not in pair and 'JPY' not in pair else (2 if 'JPY' in pair else 1)),
            'high': round(c_high, 5 if 'BTC' not in pair and 'JPY' not in pair else (2 if 'JPY' in pair else 1)),
            'low': round(c_low, 5 if 'BTC' not in pair and 'JPY' not in pair else (2 if 'JPY' in pair else 1)),
            'close': round(c_close, 5 if 'BTC' not in pair and 'JPY' not in pair else (2 if 'JPY' in pair else 1)),
            'time': c_time
        })
        current_price = c_close

    return jsonify(candles)

@app.route('/api/analyze')
def analyze():
    pair = request.args.get('pair', 'EURUSD')
    tf = request.args.get('tf', '1m')
    base = BASE_PRICES.get(pair, 1.08640)
    
    # Определение направления и расчет цели
    direction = random.choice(['CALL', 'PUT'])
    confidence = random.randint(84, 96)
    
    spread = 0.00035 if 'JPY' not in pair and 'BTC' not in pair else (0.08 if 'JPY' in pair else 85.0)
    target_offset = spread if direction == 'CALL' else -spread
    
    current_entry = base + (random.random() - 0.5) * spread
    target_price = current_entry + target_offset
    
    decimals = 2 if 'JPY' in pair or 'BTC' in pair else 5
    
    return jsonify({
        'pair': pair,
        'timeframe': tf,
        'dir_type': direction,
        'confidence': confidence,
        'price': round(current_entry, decimals),
        'target_price': round(target_price, decimals)
    })

if __name__ == '__main__':
    # host='127.0.0.1' для локального запуска
    app.run(host='127.0.0.1', port=5000, debug=True)