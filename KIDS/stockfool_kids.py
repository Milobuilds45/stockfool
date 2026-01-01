#!/usr/bin/env python3
"""
StockFool Kids - Teaching Kids About Investing Through Their Interests!

This app helps kids learn about stock investing by translating
complex financial concepts into language from their favorite interests
like sports, anime, K-pop, comics, gaming, and more!
"""

import json
import os
from datetime import datetime, timedelta
from pathlib import Path

# Try to import yfinance for real stock data
try:
    import yfinance as yf
    HAS_YFINANCE = True
except ImportError:
    HAS_YFINANCE = False
    print("Note: Install 'yfinance' for real stock data: pip install yfinance")


class StockFoolKids:
    def __init__(self):
        self.themes = self._load_themes()
        self.current_theme = None

    def _load_themes(self):
        """Load interest themes from JSON file."""
        themes_path = Path(__file__).parent / "themes.json"
        try:
            with open(themes_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Error: themes.json not found at {themes_path}")
            return {}

    def show_interests(self):
        """Display available interests for kids to choose from."""
        print("\n" + "=" * 60)
        print("🌟 WELCOME TO STOCKFOOL KIDS! 🌟")
        print("=" * 60)
        print("\nPick what you love, and we'll teach you about investing!\n")

        interests = list(self.themes.keys())
        for i, interest in enumerate(interests, 1):
            theme = self.themes[interest]
            print(f"  {i}. {theme['emoji']} {theme['name']}")

        print("\n" + "-" * 60)
        return interests

    def select_interest(self, choice):
        """Set the current theme based on user's interest choice."""
        interests = list(self.themes.keys())
        if isinstance(choice, int) and 1 <= choice <= len(interests):
            self.current_theme = self.themes[interests[choice - 1]]
            return True
        elif isinstance(choice, str) and choice.lower() in self.themes:
            self.current_theme = self.themes[choice.lower()]
            return True
        return False

    def get_stock_data(self, ticker):
        """Fetch real stock data using yfinance."""
        if not HAS_YFINANCE:
            return self._get_demo_data(ticker)

        try:
            stock = yf.Ticker(ticker)
            info = stock.info

            # Get historical data for momentum calculation
            hist = stock.history(period="1y")
            hist_6m = stock.history(period="6mo")

            if hist.empty or not info:
                return None

            # Calculate metrics
            current_price = info.get('currentPrice') or info.get('regularMarketPrice', 0)

            # Growth metrics
            revenue_growth = info.get('revenueGrowth', 0) or 0
            earnings_growth = info.get('earningsGrowth', 0) or 0

            # Profitability
            profit_margin = info.get('profitMargins', 0) or 0
            roe = info.get('returnOnEquity', 0) or 0

            # Valuation
            pe_ratio = info.get('trailingPE') or info.get('forwardPE', 0) or 0
            peg_ratio = info.get('pegRatio', 0) or 0

            # Calculate simple PEG if not available
            if peg_ratio == 0 and pe_ratio > 0 and earnings_growth > 0:
                peg_ratio = pe_ratio / (earnings_growth * 100)

            # Momentum - price vs moving averages
            if len(hist) >= 50:
                sma_50 = hist['Close'].tail(50).mean()
                sma_200 = hist['Close'].tail(200).mean() if len(hist) >= 200 else hist['Close'].mean()
                above_50 = current_price > sma_50
                above_200 = current_price > sma_200
            else:
                above_50 = above_200 = True
                sma_50 = sma_200 = current_price

            # 6-month performance
            if not hist_6m.empty:
                start_price = hist_6m['Close'].iloc[0]
                six_month_return = ((current_price - start_price) / start_price) * 100
            else:
                six_month_return = 0

            return {
                'ticker': ticker.upper(),
                'name': info.get('longName', ticker.upper()),
                'sector': info.get('sector', 'Unknown'),
                'industry': info.get('industry', 'Unknown'),
                'current_price': current_price,
                'revenue_growth': revenue_growth * 100,  # Convert to percentage
                'earnings_growth': earnings_growth * 100,
                'profit_margin': profit_margin * 100,
                'roe': roe * 100 if roe else 0,
                'pe_ratio': pe_ratio,
                'peg_ratio': peg_ratio,
                'above_50_sma': above_50,
                'above_200_sma': above_200,
                'sma_50': sma_50,
                'sma_200': sma_200,
                'six_month_return': six_month_return,
                'market_cap': info.get('marketCap', 0),
                'description': info.get('longBusinessSummary', ''),
                '52_week_high': info.get('fiftyTwoWeekHigh', 0),
                '52_week_low': info.get('fiftyTwoWeekLow', 0),
            }
        except Exception as e:
            print(f"Error fetching data for {ticker}: {e}")
            return None

    def _get_demo_data(self, ticker):
        """Return demo data when yfinance isn't available."""
        # Demo data for common stocks kids might know
        demo_stocks = {
            'DIS': {
                'name': 'The Walt Disney Company',
                'sector': 'Communication Services',
                'industry': 'Entertainment',
                'current_price': 112.50,
                'revenue_growth': 8.5,
                'earnings_growth': 15.2,
                'profit_margin': 4.2,
                'roe': 3.8,
                'pe_ratio': 42.5,
                'peg_ratio': 2.8,
                'above_50_sma': True,
                'above_200_sma': True,
                'six_month_return': 12.5,
                'description': 'Disney makes movies, runs theme parks, and owns streaming services like Disney+!',
            },
            'NFLX': {
                'name': 'Netflix Inc',
                'sector': 'Communication Services',
                'industry': 'Entertainment',
                'current_price': 485.20,
                'revenue_growth': 16.0,
                'earnings_growth': 45.0,
                'profit_margin': 18.5,
                'roe': 28.5,
                'pe_ratio': 35.2,
                'peg_ratio': 0.78,
                'above_50_sma': True,
                'above_200_sma': True,
                'six_month_return': 28.4,
                'description': 'Netflix is where you watch your favorite shows and movies!',
            },
            'RBLX': {
                'name': 'Roblox Corporation',
                'sector': 'Communication Services',
                'industry': 'Electronic Gaming',
                'current_price': 45.80,
                'revenue_growth': 25.0,
                'earnings_growth': -15.0,
                'profit_margin': -25.0,
                'roe': -18.0,
                'pe_ratio': 0,
                'peg_ratio': 0,
                'above_50_sma': True,
                'above_200_sma': False,
                'six_month_return': 5.2,
                'description': 'Roblox is the game platform where you can play millions of games!',
            },
            'AAPL': {
                'name': 'Apple Inc',
                'sector': 'Technology',
                'industry': 'Consumer Electronics',
                'current_price': 178.50,
                'revenue_growth': 5.0,
                'earnings_growth': 8.0,
                'profit_margin': 26.0,
                'roe': 160.0,
                'pe_ratio': 28.5,
                'peg_ratio': 3.5,
                'above_50_sma': True,
                'above_200_sma': True,
                'six_month_return': 15.2,
                'description': 'Apple makes iPhones, iPads, Macs, and Apple Watch!',
            },
            'NKE': {
                'name': 'Nike Inc',
                'sector': 'Consumer Cyclical',
                'industry': 'Footwear & Accessories',
                'current_price': 98.75,
                'revenue_growth': 3.0,
                'earnings_growth': 5.0,
                'profit_margin': 11.5,
                'roe': 35.0,
                'pe_ratio': 25.0,
                'peg_ratio': 5.0,
                'above_50_sma': False,
                'above_200_sma': False,
                'six_month_return': -8.5,
                'description': 'Nike makes sneakers and sports gear for athletes!',
            }
        }

        ticker = ticker.upper()
        if ticker in demo_stocks:
            data = demo_stocks[ticker]
            data['ticker'] = ticker
            data['market_cap'] = 100000000000
            data['sma_50'] = data['current_price'] * 0.98
            data['sma_200'] = data['current_price'] * 0.95
            data['52_week_high'] = data['current_price'] * 1.15
            data['52_week_low'] = data['current_price'] * 0.75
            return data

        # Generate random-ish data for unknown tickers
        return {
            'ticker': ticker,
            'name': f'{ticker} Company',
            'sector': 'Unknown',
            'industry': 'Unknown',
            'current_price': 50.0,
            'revenue_growth': 10.0,
            'earnings_growth': 12.0,
            'profit_margin': 8.0,
            'roe': 15.0,
            'pe_ratio': 20.0,
            'peg_ratio': 1.7,
            'above_50_sma': True,
            'above_200_sma': True,
            'sma_50': 48.0,
            'sma_200': 45.0,
            'six_month_return': 8.0,
            'market_cap': 10000000000,
            'description': f'A company with ticker symbol {ticker}.',
            '52_week_high': 55.0,
            '52_week_low': 35.0,
        }

    def calculate_score(self, data):
        """Calculate the investment score using the 4-pillar framework."""

        # PILLAR 1: FUNDAMENTALS (50% weight)
        # Growth score (0-5)
        growth_avg = (data['revenue_growth'] + data['earnings_growth']) / 2
        if growth_avg > 30:
            growth_score = 5
        elif growth_avg > 20:
            growth_score = 4
        elif growth_avg > 10:
            growth_score = 3
        elif growth_avg > 0:
            growth_score = 2
        else:
            growth_score = 1

        # Profitability score (0-5)
        if data['profit_margin'] > 20 and data['roe'] > 20:
            profit_score = 5
        elif data['profit_margin'] > 10 and data['roe'] > 15:
            profit_score = 4
        elif data['profit_margin'] > 5 and data['roe'] > 10:
            profit_score = 3
        elif data['profit_margin'] > 0:
            profit_score = 2
        else:
            profit_score = 1

        fundamental_score = (growth_score + profit_score) / 2

        # PILLAR 2: VALUATION (20% weight)
        peg = data['peg_ratio']
        if peg <= 0:  # No earnings or negative
            valuation_score = 2  # Neutral - can't calculate
        elif peg < 0.8:
            valuation_score = 5
        elif peg < 1.2:
            valuation_score = 4
        elif peg < 1.8:
            valuation_score = 3
        elif peg < 2.5:
            valuation_score = 2
        else:
            valuation_score = 1

        # PILLAR 3: MOMENTUM (20% weight)
        momentum_points = 0
        if data['above_50_sma']:
            momentum_points += 2
        if data['above_200_sma']:
            momentum_points += 2
        if data['six_month_return'] > 20:
            momentum_points += 1
        elif data['six_month_return'] < -10:
            momentum_points -= 1

        momentum_score = max(1, min(5, momentum_points + 1))

        # PILLAR 4: INDUSTRY (10% weight) - simplified for kids
        # Give bonus for tech/entertainment sectors kids know
        fun_sectors = ['Technology', 'Communication Services', 'Consumer Cyclical']
        if data.get('sector') in fun_sectors:
            industry_score = 4
        else:
            industry_score = 3

        # Calculate final score
        total_score = (
            (fundamental_score * 0.50) +
            (valuation_score * 0.20) +
            (momentum_score * 0.20) +
            (industry_score * 0.10)
        ) * 20  # Scale to 0-100

        return {
            'total': round(total_score),
            'fundamental': fundamental_score,
            'valuation': valuation_score,
            'momentum': momentum_score,
            'industry': industry_score,
            'growth_score': growth_score,
            'profit_score': profit_score,
        }

    def get_verdict(self, score):
        """Get the verdict based on score."""
        if score >= 85:
            return 'strong_buy'
        elif score >= 70:
            return 'buy'
        elif score >= 55:
            return 'watch'
        else:
            return 'avoid'

    def format_number(self, num):
        """Format large numbers in a kid-friendly way."""
        if num >= 1_000_000_000_000:
            return f"${num/1_000_000_000_000:.1f} trillion"
        elif num >= 1_000_000_000:
            return f"${num/1_000_000_000:.1f} billion"
        elif num >= 1_000_000:
            return f"${num/1_000_000:.1f} million"
        else:
            return f"${num:,.0f}"

    def generate_kid_report(self, data, scores):
        """Generate a fun, themed report for kids."""
        theme = self.current_theme
        verdict = self.get_verdict(scores['total'])

        report = []
        report.append("\n" + "=" * 60)
        report.append(f"{theme['emoji']} {theme['name'].upper()} STOCK REPORT {theme['emoji']}")
        report.append("=" * 60)

        # Company intro in kid terms
        report.append(f"\n📊 {theme['stock'].upper()}: {data['name']} ({data['ticker']})")
        report.append("-" * 60)

        # What does this company do? (Kid-friendly)
        if data.get('description'):
            desc = data['description'][:200] + "..." if len(data.get('description', '')) > 200 else data.get('description', '')
            report.append(f"\n🤔 What do they do?\n   {desc}")

        # The BIG verdict
        report.append(f"\n{'⭐' * 5}")
        report.append(f"VERDICT: {theme[verdict]}")
        report.append(f"Score: {scores['total']}/100")
        report.append(f"{'⭐' * 5}")

        # Explain the score in theme language
        if scores['total'] >= 85:
            report.append(f"\n🎉 {theme['score_high']}")
        elif scores['total'] >= 70:
            report.append(f"\n👍 {theme['score_medium']}")
        else:
            report.append(f"\n⏳ {theme['score_low']}")

        # Break down the pillars in kid terms
        report.append(f"\n{'─' * 60}")
        report.append("📈 THE BREAKDOWN:")
        report.append(f"{'─' * 60}")

        # Fundamentals
        report.append(f"\n1️⃣ HOW WELL ARE THEY DOING? ({theme['growth']})")
        if scores['fundamental'] >= 4:
            report.append(f"   ✅ {theme['fundamentals_good']}")
        else:
            report.append(f"   ⚠️ {theme['fundamentals_bad']}")
        report.append(f"   Score: {'⭐' * round(scores['fundamental'])}")

        # Valuation
        report.append(f"\n2️⃣ IS THE PRICE RIGHT? ({theme['price']})")
        if scores['valuation'] >= 4:
            report.append(f"   ✅ {theme['valuation_good']}")
        else:
            report.append(f"   ⚠️ {theme['valuation_bad']}")
        report.append(f"   Score: {'⭐' * round(scores['valuation'])}")

        # Momentum
        report.append(f"\n3️⃣ ARE THEY ON A ROLL? ({theme['momentum']})")
        if scores['momentum'] >= 4:
            report.append(f"   ✅ {theme['momentum_good']}")
        else:
            report.append(f"   ⚠️ {theme['momentum_bad']}")
        report.append(f"   Score: {'⭐' * round(scores['momentum'])}")

        # Industry
        report.append(f"\n4️⃣ IS THEIR WORLD EXCITING? (Industry)")
        if scores['industry'] >= 4:
            report.append(f"   ✅ {theme['industry_good']}")
        else:
            report.append(f"   ⚠️ {theme['industry_bad']}")
        report.append(f"   Score: {'⭐' * round(scores['industry'])}")

        # Fun tip
        report.append(f"\n{'─' * 60}")
        report.append(f"💡 PRO TIP: {theme['entry_tip']}")
        report.append(f"\n⚠️ REMEMBER: {theme['risk_explain']}")

        return "\n".join(report)

    def generate_adult_reference(self, data, scores):
        """Generate the real stock data reference for adults."""
        report = []
        report.append("\n" + "=" * 60)
        report.append("📊 ADULT REFERENCE - REAL STOCK DATA")
        report.append("=" * 60)

        report.append(f"\n{data['name']} ({data['ticker']})")
        report.append(f"Sector: {data.get('sector', 'N/A')} | Industry: {data.get('industry', 'N/A')}")
        report.append(f"Current Price: ${data['current_price']:.2f}")

        if data.get('market_cap'):
            report.append(f"Market Cap: {self.format_number(data['market_cap'])}")

        report.append(f"\n{'─' * 60}")
        report.append("FUNDAMENTAL METRICS:")
        report.append(f"  Revenue Growth: {data['revenue_growth']:.1f}%")
        report.append(f"  Earnings Growth: {data['earnings_growth']:.1f}%")
        report.append(f"  Profit Margin: {data['profit_margin']:.1f}%")
        report.append(f"  Return on Equity (ROE): {data['roe']:.1f}%")

        report.append(f"\n{'─' * 60}")
        report.append("VALUATION METRICS:")
        report.append(f"  P/E Ratio: {data['pe_ratio']:.2f}" if data['pe_ratio'] else "  P/E Ratio: N/A (no earnings)")
        report.append(f"  PEG Ratio: {data['peg_ratio']:.2f}" if data['peg_ratio'] else "  PEG Ratio: N/A")

        peg_explain = ""
        if data['peg_ratio']:
            if data['peg_ratio'] < 1:
                peg_explain = "(Undervalued - growth exceeds valuation)"
            elif data['peg_ratio'] < 1.5:
                peg_explain = "(Fair value)"
            elif data['peg_ratio'] < 2.5:
                peg_explain = "(Somewhat expensive)"
            else:
                peg_explain = "(Expensive - valuation exceeds growth)"
            report.append(f"  {peg_explain}")

        report.append(f"\n{'─' * 60}")
        report.append("TECHNICAL INDICATORS:")
        report.append(f"  Price vs 50-day SMA: {'Above ✓' if data['above_50_sma'] else 'Below ✗'} (${data.get('sma_50', 0):.2f})")
        report.append(f"  Price vs 200-day SMA: {'Above ✓' if data['above_200_sma'] else 'Below ✗'} (${data.get('sma_200', 0):.2f})")
        report.append(f"  6-Month Return: {data['six_month_return']:.1f}%")
        report.append(f"  52-Week Range: ${data.get('52_week_low', 0):.2f} - ${data.get('52_week_high', 0):.2f}")

        report.append(f"\n{'─' * 60}")
        report.append("FRAMEWORK SCORE BREAKDOWN:")
        report.append(f"  Fundamentals (50%): {scores['fundamental']:.1f}/5")
        report.append(f"  Valuation (20%): {scores['valuation']:.1f}/5")
        report.append(f"  Momentum (20%): {scores['momentum']:.1f}/5")
        report.append(f"  Industry (10%): {scores['industry']:.1f}/5")
        report.append(f"  TOTAL SCORE: {scores['total']}/100")

        verdict_map = {
            'strong_buy': 'STRONG BUY - High score indicates strong fundamentals + reasonable valuation + positive momentum',
            'buy': 'BUY - Good opportunity, consider on pullback',
            'watch': 'WATCH - Monitor for improvement before buying',
            'avoid': 'AVOID - Score too low, wait for better conditions'
        }
        verdict = self.get_verdict(scores['total'])
        report.append(f"\n  VERDICT: {verdict_map[verdict]}")

        report.append(f"\n{'─' * 60}")
        report.append("USEFUL LINKS:")
        report.append(f"  Yahoo Finance: https://finance.yahoo.com/quote/{data['ticker']}")
        report.append(f"  TradingView: https://www.tradingview.com/symbols/{data['ticker']}")
        report.append(f"  Finviz: https://finviz.com/quote.ashx?t={data['ticker']}")

        report.append("\n" + "=" * 60)
        report.append("⚠️ DISCLAIMER: This is for educational purposes only.")
        report.append("   Always do your own research before investing.")
        report.append("   Past performance does not guarantee future results.")
        report.append("=" * 60)

        return "\n".join(report)

    def analyze_stock(self, ticker):
        """Main function to analyze a stock with the current theme."""
        if not self.current_theme:
            print("Please select an interest first!")
            return None

        print(f"\n🔍 Looking up {ticker.upper()}...")

        data = self.get_stock_data(ticker)
        if not data:
            print(f"❌ Couldn't find data for {ticker}. Try another stock!")
            return None

        scores = self.calculate_score(data)

        # Generate both reports
        kid_report = self.generate_kid_report(data, scores)
        adult_report = self.generate_adult_reference(data, scores)

        return kid_report + "\n" + adult_report


def main():
    """Run the interactive StockFool Kids application."""
    app = StockFoolKids()

    print("\n" + "🌟" * 20)
    print("   STOCKFOOL KIDS - Learn Investing Through Fun!")
    print("🌟" * 20)

    while True:
        # Show interests
        interests = app.show_interests()

        # Get choice
        try:
            choice = input("\n👉 Pick a number (or 'quit' to exit): ").strip()

            if choice.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Bye! Keep learning about investing!")
                break

            choice = int(choice)
            if not app.select_interest(choice):
                print("❌ Invalid choice! Pick a number from the list.")
                continue

        except ValueError:
            print("❌ Please enter a number!")
            continue

        print(f"\n✅ Great choice! {app.current_theme['emoji']} {app.current_theme['name']} mode activated!")

        # Stock analysis loop
        while True:
            ticker = input("\n📈 Enter a stock ticker (like 'DIS' for Disney, or 'back' to change interest): ").strip().upper()

            if ticker.lower() == 'back':
                break

            if not ticker or len(ticker) > 5:
                print("❌ Please enter a valid stock ticker (1-5 letters)")
                continue

            result = app.analyze_stock(ticker)
            if result:
                print(result)

            another = input("\n🔄 Analyze another stock? (yes/no): ").strip().lower()
            if another not in ['yes', 'y', 'yeah', 'yep']:
                break

    print("\n" + "=" * 60)
    print("Thanks for using StockFool Kids!")
    print("Remember: Investing is a journey, not a race!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
