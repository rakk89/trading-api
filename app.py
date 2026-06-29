from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route("/api/trading-report", methods=["GET"])
def report():
    ticker = request.args.get("ticker", "SPY")

    # هنا مؤقتًا تقرير تجريبي (لين نربط TradingAgents)
    return jsonify({
        "ticker": ticker,
        "analysis": "Market analysis placeholder - deployment working ✔️"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)