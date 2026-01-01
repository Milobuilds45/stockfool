#!/usr/bin/env python3
"""
StockFool Kids - Web Interface
Run with: python3 web_app.py
Then open: http://localhost:5000
"""

from flask import Flask, render_template_string, request, jsonify
from stockfool_kids import StockFoolKids

app = Flask(__name__)
stock_app = StockFoolKids()

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>StockFool Kids - Learn Investing!</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 900px;
            margin: 0 auto;
        }

        header {
            text-align: center;
            color: white;
            padding: 30px 0;
        }

        header h1 {
            font-size: 2.5em;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            margin-bottom: 10px;
        }

        header p {
            font-size: 1.2em;
            opacity: 0.9;
        }

        .card {
            background: white;
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 20px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }

        .interests-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin-bottom: 20px;
        }

        .interest-btn {
            padding: 20px;
            border: 3px solid #e0e0e0;
            border-radius: 15px;
            background: white;
            cursor: pointer;
            transition: all 0.3s ease;
            text-align: center;
            font-size: 1em;
        }

        .interest-btn:hover {
            transform: translateY(-5px);
            box-shadow: 0 5px 20px rgba(0,0,0,0.15);
        }

        .interest-btn.selected {
            border-color: #667eea;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }

        .interest-btn .emoji {
            font-size: 2em;
            display: block;
            margin-bottom: 8px;
        }

        .stock-input-section {
            display: none;
            margin-top: 20px;
        }

        .stock-input-section.visible {
            display: block;
        }

        .input-group {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
        }

        .input-group input {
            flex: 1;
            padding: 15px 20px;
            font-size: 1.2em;
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            text-transform: uppercase;
        }

        .input-group input:focus {
            outline: none;
            border-color: #667eea;
        }

        .btn-analyze {
            padding: 15px 40px;
            font-size: 1.2em;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            transition: transform 0.2s;
        }

        .btn-analyze:hover {
            transform: scale(1.05);
        }

        .btn-analyze:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }

        .quick-picks {
            margin-bottom: 20px;
        }

        .quick-picks p {
            color: #666;
            margin-bottom: 10px;
        }

        .quick-btn {
            padding: 8px 16px;
            margin: 3px;
            border: 2px solid #667eea;
            background: white;
            color: #667eea;
            border-radius: 20px;
            cursor: pointer;
            font-size: 0.9em;
            transition: all 0.2s;
        }

        .quick-btn:hover {
            background: #667eea;
            color: white;
        }

        #results {
            display: none;
        }

        #results.visible {
            display: block;
        }

        .result-section {
            margin-bottom: 25px;
        }

        .result-header {
            display: flex;
            align-items: center;
            gap: 15px;
            margin-bottom: 15px;
        }

        .result-header .emoji {
            font-size: 3em;
        }

        .result-header h2 {
            color: #333;
        }

        .verdict-box {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            padding: 25px;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 20px;
        }

        .verdict-box.strong-buy { background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); color: white; }
        .verdict-box.buy { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; }
        .verdict-box.watch { background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); color: white; }
        .verdict-box.avoid { background: linear-gradient(135deg, #ff416c 0%, #ff4b2b 100%); color: white; }

        .verdict-box h3 {
            font-size: 1.8em;
            margin-bottom: 10px;
        }

        .score-display {
            font-size: 3em;
            font-weight: bold;
        }

        .breakdown {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
        }

        .pillar-card {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 12px;
            border-left: 4px solid #667eea;
        }

        .pillar-card h4 {
            color: #333;
            margin-bottom: 10px;
            font-size: 1em;
        }

        .pillar-card .stars {
            font-size: 1.5em;
            margin-bottom: 10px;
        }

        .pillar-card p {
            color: #666;
            font-size: 0.9em;
            line-height: 1.5;
        }

        .tips-box {
            background: #fff3cd;
            border: 1px solid #ffc107;
            padding: 20px;
            border-radius: 12px;
            margin-top: 20px;
        }

        .tips-box h4 {
            color: #856404;
            margin-bottom: 10px;
        }

        .tips-box p {
            color: #856404;
            margin-bottom: 8px;
        }

        .adult-section {
            background: #f8f9fa;
            border-radius: 12px;
            margin-top: 30px;
            overflow: hidden;
        }

        .adult-header {
            background: #343a40;
            color: white;
            padding: 15px 20px;
            cursor: pointer;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .adult-header:hover {
            background: #495057;
        }

        .adult-content {
            display: none;
            padding: 20px;
        }

        .adult-content.visible {
            display: block;
        }

        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 20px;
        }

        .metric-group h5 {
            color: #667eea;
            margin-bottom: 10px;
            border-bottom: 1px solid #e0e0e0;
            padding-bottom: 5px;
        }

        .metric-row {
            display: flex;
            justify-content: space-between;
            padding: 5px 0;
            border-bottom: 1px dashed #e0e0e0;
        }

        .metric-label {
            color: #666;
        }

        .metric-value {
            font-weight: bold;
            color: #333;
        }

        .links-section a {
            display: inline-block;
            margin: 5px;
            padding: 8px 16px;
            background: #667eea;
            color: white;
            text-decoration: none;
            border-radius: 5px;
            font-size: 0.9em;
        }

        .links-section a:hover {
            background: #764ba2;
        }

        .disclaimer {
            margin-top: 20px;
            padding: 15px;
            background: #fff3cd;
            border-radius: 8px;
            font-size: 0.85em;
            color: #856404;
        }

        .loading {
            text-align: center;
            padding: 40px;
            display: none;
        }

        .loading.visible {
            display: block;
        }

        .spinner {
            width: 50px;
            height: 50px;
            border: 5px solid #f3f3f3;
            border-top: 5px solid #667eea;
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin: 0 auto 20px;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        .error-box {
            background: #f8d7da;
            border: 1px solid #f5c6cb;
            color: #721c24;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            display: none;
        }

        .error-box.visible {
            display: block;
        }

        @media (max-width: 600px) {
            header h1 { font-size: 1.8em; }
            .interests-grid { grid-template-columns: repeat(2, 1fr); }
            .input-group { flex-direction: column; }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🌟 StockFool Kids 🌟</h1>
            <p>Learn about investing through what YOU love!</p>
        </header>

        <div class="card">
            <h2 style="margin-bottom: 20px; color: #333;">Step 1: Pick Your Interest!</h2>
            <div class="interests-grid" id="interests">
                {% for key, theme in themes.items() %}
                <button class="interest-btn" data-interest="{{ key }}">
                    <span class="emoji">{{ theme.emoji }}</span>
                    {{ theme.name }}
                </button>
                {% endfor %}
            </div>

            <div class="stock-input-section" id="stockInput">
                <h2 style="margin-bottom: 20px; color: #333;">Step 2: Pick a Stock!</h2>

                <div class="quick-picks">
                    <p>🎯 Quick picks (stocks you might know!):</p>
                    <button class="quick-btn" data-ticker="DIS">Disney</button>
                    <button class="quick-btn" data-ticker="NFLX">Netflix</button>
                    <button class="quick-btn" data-ticker="AAPL">Apple</button>
                    <button class="quick-btn" data-ticker="NKE">Nike</button>
                    <button class="quick-btn" data-ticker="SBUX">Starbucks</button>
                    <button class="quick-btn" data-ticker="MCD">McDonald's</button>
                    <button class="quick-btn" data-ticker="TSLA">Tesla</button>
                    <button class="quick-btn" data-ticker="AMZN">Amazon</button>
                    <button class="quick-btn" data-ticker="RBLX">Roblox</button>
                    <button class="quick-btn" data-ticker="GOOG">Google</button>
                </div>

                <div class="input-group">
                    <input type="text" id="tickerInput" placeholder="Or type a stock symbol (like AAPL)" maxlength="5">
                    <button class="btn-analyze" id="analyzeBtn">🔍 Analyze!</button>
                </div>
            </div>
        </div>

        <div class="card loading" id="loading">
            <div class="spinner"></div>
            <p style="font-size: 1.2em; color: #666;">Looking up that stock for you...</p>
        </div>

        <div class="card error-box" id="error">
            <h3>😕 Oops!</h3>
            <p id="errorMessage">Something went wrong. Try another stock!</p>
        </div>

        <div class="card" id="results">
            <!-- Results will be inserted here -->
        </div>
    </div>

    <script>
        let selectedInterest = null;

        // Interest selection
        document.querySelectorAll('.interest-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                document.querySelectorAll('.interest-btn').forEach(b => b.classList.remove('selected'));
                btn.classList.add('selected');
                selectedInterest = btn.dataset.interest;
                document.getElementById('stockInput').classList.add('visible');
            });
        });

        // Quick pick buttons
        document.querySelectorAll('.quick-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                document.getElementById('tickerInput').value = btn.dataset.ticker;
                analyzeStock();
            });
        });

        // Analyze button
        document.getElementById('analyzeBtn').addEventListener('click', analyzeStock);

        // Enter key
        document.getElementById('tickerInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') analyzeStock();
        });

        async function analyzeStock() {
            const ticker = document.getElementById('tickerInput').value.trim().toUpperCase();

            if (!selectedInterest) {
                alert('Please pick an interest first!');
                return;
            }

            if (!ticker || ticker.length > 5) {
                alert('Please enter a valid stock symbol (1-5 letters)');
                return;
            }

            // Show loading
            document.getElementById('loading').classList.add('visible');
            document.getElementById('results').classList.remove('visible');
            document.getElementById('error').classList.remove('visible');

            try {
                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ ticker, interest: selectedInterest })
                });

                const data = await response.json();

                document.getElementById('loading').classList.remove('visible');

                if (data.error) {
                    document.getElementById('errorMessage').textContent = data.error;
                    document.getElementById('error').classList.add('visible');
                    return;
                }

                displayResults(data);

            } catch (err) {
                document.getElementById('loading').classList.remove('visible');
                document.getElementById('errorMessage').textContent = 'Connection error. Please try again!';
                document.getElementById('error').classList.add('visible');
            }
        }

        function displayResults(data) {
            const theme = data.theme;
            const stock = data.stock;
            const scores = data.scores;
            const verdict = data.verdict;

            let verdictClass = verdict.replace('_', '-');

            let html = `
                <div class="result-section">
                    <div class="result-header">
                        <span class="emoji">${theme.emoji}</span>
                        <div>
                            <h2>${theme.name} Report</h2>
                            <p style="color: #666;">${stock.name} (${stock.ticker})</p>
                        </div>
                    </div>

                    <div class="verdict-box ${verdictClass}">
                        <h3>${theme[verdict]}</h3>
                        <div class="score-display">${scores.total}/100</div>
                    </div>

                    <p style="font-size: 1.1em; margin-bottom: 20px; color: #333;">
                        ${scores.total >= 85 ? theme.score_high : (scores.total >= 70 ? theme.score_medium : theme.score_low)}
                    </p>

                    <h3 style="margin-bottom: 15px;">📊 The Breakdown</h3>
                    <div class="breakdown">
                        <div class="pillar-card">
                            <h4>1️⃣ How Well Are They Doing?</h4>
                            <div class="stars">${'⭐'.repeat(Math.round(scores.fundamental))}</div>
                            <p>${scores.fundamental >= 4 ? theme.fundamentals_good : theme.fundamentals_bad}</p>
                        </div>
                        <div class="pillar-card">
                            <h4>2️⃣ Is The Price Right?</h4>
                            <div class="stars">${'⭐'.repeat(Math.round(scores.valuation))}</div>
                            <p>${scores.valuation >= 4 ? theme.valuation_good : theme.valuation_bad}</p>
                        </div>
                        <div class="pillar-card">
                            <h4>3️⃣ Are They On A Roll?</h4>
                            <div class="stars">${'⭐'.repeat(Math.round(scores.momentum))}</div>
                            <p>${scores.momentum >= 4 ? theme.momentum_good : theme.momentum_bad}</p>
                        </div>
                        <div class="pillar-card">
                            <h4>4️⃣ Is Their World Exciting?</h4>
                            <div class="stars">${'⭐'.repeat(Math.round(scores.industry))}</div>
                            <p>${scores.industry >= 4 ? theme.industry_good : theme.industry_bad}</p>
                        </div>
                    </div>

                    <div class="tips-box">
                        <h4>💡 Pro Tip</h4>
                        <p>${theme.entry_tip}</p>
                        <p><strong>⚠️ Remember:</strong> ${theme.risk_explain}</p>
                    </div>
                </div>

                <div class="adult-section">
                    <div class="adult-header" onclick="toggleAdult()">
                        <span>📊 For Grown-Ups: Real Stock Data</span>
                        <span id="adultToggle">▼</span>
                    </div>
                    <div class="adult-content" id="adultContent">
                        <div class="metrics-grid">
                            <div class="metric-group">
                                <h5>📈 Fundamentals</h5>
                                <div class="metric-row">
                                    <span class="metric-label">Revenue Growth</span>
                                    <span class="metric-value">${stock.revenue_growth.toFixed(1)}%</span>
                                </div>
                                <div class="metric-row">
                                    <span class="metric-label">Earnings Growth</span>
                                    <span class="metric-value">${stock.earnings_growth.toFixed(1)}%</span>
                                </div>
                                <div class="metric-row">
                                    <span class="metric-label">Profit Margin</span>
                                    <span class="metric-value">${stock.profit_margin.toFixed(1)}%</span>
                                </div>
                                <div class="metric-row">
                                    <span class="metric-label">ROE</span>
                                    <span class="metric-value">${stock.roe.toFixed(1)}%</span>
                                </div>
                            </div>
                            <div class="metric-group">
                                <h5>💰 Valuation</h5>
                                <div class="metric-row">
                                    <span class="metric-label">P/E Ratio</span>
                                    <span class="metric-value">${stock.pe_ratio ? stock.pe_ratio.toFixed(2) : 'N/A'}</span>
                                </div>
                                <div class="metric-row">
                                    <span class="metric-label">PEG Ratio</span>
                                    <span class="metric-value">${stock.peg_ratio ? stock.peg_ratio.toFixed(2) : 'N/A'}</span>
                                </div>
                                <div class="metric-row">
                                    <span class="metric-label">Current Price</span>
                                    <span class="metric-value">$${stock.current_price.toFixed(2)}</span>
                                </div>
                            </div>
                            <div class="metric-group">
                                <h5>📊 Technical</h5>
                                <div class="metric-row">
                                    <span class="metric-label">vs 50-day SMA</span>
                                    <span class="metric-value">${stock.above_50_sma ? '✅ Above' : '❌ Below'}</span>
                                </div>
                                <div class="metric-row">
                                    <span class="metric-label">vs 200-day SMA</span>
                                    <span class="metric-value">${stock.above_200_sma ? '✅ Above' : '❌ Below'}</span>
                                </div>
                                <div class="metric-row">
                                    <span class="metric-label">6-Month Return</span>
                                    <span class="metric-value">${stock.six_month_return.toFixed(1)}%</span>
                                </div>
                            </div>
                            <div class="metric-group">
                                <h5>🎯 Framework Score</h5>
                                <div class="metric-row">
                                    <span class="metric-label">Fundamentals (50%)</span>
                                    <span class="metric-value">${scores.fundamental.toFixed(1)}/5</span>
                                </div>
                                <div class="metric-row">
                                    <span class="metric-label">Valuation (20%)</span>
                                    <span class="metric-value">${scores.valuation.toFixed(1)}/5</span>
                                </div>
                                <div class="metric-row">
                                    <span class="metric-label">Momentum (20%)</span>
                                    <span class="metric-value">${scores.momentum.toFixed(1)}/5</span>
                                </div>
                                <div class="metric-row">
                                    <span class="metric-label">Industry (10%)</span>
                                    <span class="metric-value">${scores.industry.toFixed(1)}/5</span>
                                </div>
                            </div>
                        </div>

                        <div class="links-section">
                            <h5 style="margin-bottom: 10px;">🔗 Research Links</h5>
                            <a href="https://finance.yahoo.com/quote/${stock.ticker}" target="_blank">Yahoo Finance</a>
                            <a href="https://www.tradingview.com/symbols/${stock.ticker}" target="_blank">TradingView</a>
                            <a href="https://finviz.com/quote.ashx?t=${stock.ticker}" target="_blank">Finviz</a>
                        </div>

                        <div class="disclaimer">
                            <strong>⚠️ Disclaimer:</strong> This is for educational purposes only.
                            Always do your own research before investing. Past performance does not guarantee future results.
                        </div>
                    </div>
                </div>
            `;

            document.getElementById('results').innerHTML = html;
            document.getElementById('results').classList.add('visible');
            document.getElementById('results').scrollIntoView({ behavior: 'smooth' });
        }

        function toggleAdult() {
            const content = document.getElementById('adultContent');
            const toggle = document.getElementById('adultToggle');
            content.classList.toggle('visible');
            toggle.textContent = content.classList.contains('visible') ? '▲' : '▼';
        }
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE, themes=stock_app.themes)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    ticker = data.get('ticker', '').strip().upper()
    interest = data.get('interest', '')

    if not ticker or not interest:
        return jsonify({'error': 'Missing ticker or interest'})

    if interest not in stock_app.themes:
        return jsonify({'error': 'Invalid interest selected'})

    stock_app.select_interest(interest)

    stock_data = stock_app.get_stock_data(ticker)
    if not stock_data:
        return jsonify({'error': f"Couldn't find data for {ticker}. Try another stock!"})

    scores = stock_app.calculate_score(stock_data)
    verdict = stock_app.get_verdict(scores['total'])

    return jsonify({
        'theme': stock_app.current_theme,
        'stock': stock_data,
        'scores': scores,
        'verdict': verdict
    })

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🌟 StockFool Kids Web App 🌟")
    print("="*50)
    print("\nOpen your browser to: http://localhost:5000")
    print("\nPress Ctrl+C to stop the server")
    print("="*50 + "\n")
    app.run(host='0.0.0.0', port=5000, debug=False)
