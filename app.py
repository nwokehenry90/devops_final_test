"""
Wild Rydes Sample Application
A simple Flask web application for demonstration
"""

from flask import Flask, jsonify, render_template_string
import os
import socket

app = Flask(__name__)

# HTML template for the home page
HOME_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Wild Rydes</title>
    <style>
        body {
            font-family: 'Arial', sans-serif;
            margin: 0;
            padding: 0;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }
        .container {
            text-align: center;
            padding: 40px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 20px;
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        }
        h1 {
            font-size: 3em;
            margin-bottom: 20px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        .unicorn {
            font-size: 5em;
            margin: 20px 0;
            animation: float 3s ease-in-out infinite;
        }
        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-20px); }
        }
        .info {
            margin-top: 30px;
            padding: 20px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 10px;
        }
        .info p {
            margin: 10px 0;
            font-size: 1.1em;
        }
        .status {
            display: inline-block;
            padding: 5px 15px;
            background: #4ade80;
            color: #1e293b;
            border-radius: 20px;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🦄 Wild Rydes</h1>
        <div class="unicorn">🦄</div>
        <h2>The Future of Transportation</h2>
        <p style="font-size: 1.2em; margin: 20px 0;">
            Your magical ride is just a tap away!
        </p>
        <div class="info">
            <p><strong>Status:</strong> <span class="status">Running</span></p>
            <p><strong>Container:</strong> {{ hostname }}</p>
            <p><strong>Version:</strong> 2.0</p>
            <p><strong>Port:</strong> {{ port }}</p>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    """Home page endpoint"""
    hostname = socket.gethostname()
    port = os.getenv('PORT', 3000)
    return render_template_string(HOME_TEMPLATE, hostname=hostname, port=port)

@app.route('/health')
def health():
    """Health check endpoint for ALB"""
    return jsonify({
        'status': 'healthy',
        'service': 'Wild Rydes',
        'container': socket.gethostname()
    }), 200

@app.route('/api/info')
def info():
    """API endpoint returning service information"""
    return jsonify({
        'service': 'Wild Rydes',
        'version': '2.0',
        'container': socket.gethostname(),
        'port': os.getenv('PORT', 3000),
        'status': 'running'
    })

if __name__ == '__main__':
    port = int(os.getenv('PORT', 3000))
    app.run(host='0.0.0.0', port=port, debug=False)
