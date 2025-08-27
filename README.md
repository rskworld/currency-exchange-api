# 💱 Currency Exchange Rate API

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/)
[![Docker](https://img.shields.io/badge/Docker-2CA5E0?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)
[![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)

A powerful, production-ready Currency Exchange Rate API built with Flask and Docker. Get real-time and historical exchange rates for 150+ global currencies with a clean, modern interface.

![Dashboard Preview](https://rskworld.in/wp-content/uploads/2025/08/currency-exchange-dashboard.png)

## ✨ Features

- 💱 Real-time currency conversion for 150+ global currencies
- 📊 Interactive historical exchange rate charts (7, 30, 90 days)
- 🌙 Dark/Light mode toggle
- ⭐ Favorite currency pairs for quick access
- 📱 Fully responsive design
- ⚡ Built-in caching for better performance
- 🛡️ Secure API key handling
- 📈 Historical rate visualization
- 🔄 Quick swap between currencies
- 📋 Conversion history tracking

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Docker (optional)
- ExchangeRate-API key (free tier available)

### Option 1: Using Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/rskworld/currency-exchange-api.git
cd currency-exchange-api

# Copy example environment file
cp .env.example .env

# Update .env with your API key
echo "EXCHANGE_RATE_API_KEY=your_api_key_here" >> .env

# Build and start containers
docker-compose up --build

# Access the application at http://localhost:5000
```

### Option 2: Local Development

```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
cp .env.example .env
# Edit .env and add your API key

# Run the application
python app.py
```

## 🛠 API Endpoints

### Convert Currency
```http
POST /convert
Content-Type: application/json

{
    "amount": 100,
    "from_currency": "USD",
    "to_currency": "EUR"
}
```

### Get Historical Rates
```http
GET /historical?base=USD&target=EUR&days=30
```

### List Supported Currencies
```http
GET /api/currencies
```

## 🏗 Project Structure

```
currency-exchange-api/
├── .github/               # GitHub workflows and templates
├── static/                # Static files (CSS, JS, images)
├── templates/             # HTML templates
├── tests/                 # Test files
├── .dockerignore          # Files to ignore in Docker builds
├── .env.example           # Example environment variables
├── .gitignore            # Git ignore file
├── app.py                # Main application file
├── docker-compose.yml    # Docker Compose configuration
├── Dockerfile           # Docker configuration
├── LICENSE             # License file
├── README.md           # This file
└── requirements.txt    # Python dependencies
```

## 🧪 Running Tests

```bash
# Install test dependencies
pip install -r requirements-test.txt

# Run tests
pytest
```

## 🚀 Deployment

### Heroku
[![Deploy](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy?template=https://github.com/rskworld/currency-exchange-api)

### AWS Elastic Beanstalk
```bash
# Install EB CLI
pip install awsebcli

# Initialize EB
eb init -p python-3.9 currency-exchange-api --region us-west-2

# Create environment and deploy
eb create currency-exchange-api
```

## � License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 💼 Professional Support

For professional support, custom implementations, or enterprise solutions:

- **Email:** [help@rskworld.in](mailto:help@rskworld.in)
- **Phone/WhatsApp:** [+91 9330539277](tel:+919330539277)
- **Website:** [rskworld.in](https://rskworld.in)

## 🤝 Contributing

Contributions are welcome! Please read our [Contributing Guidelines](CONTRIBUTING.md) for details.

## 📝 Changelog

### v1.0.0 (2025-08-27)
- Initial release with core functionality
- Real-time conversion
- Historical rate visualization
- Dark/Light mode support
- Favorites and history features

---

<div align="center">
  <p>Made with ❤️ by <a href="https://rskworld.in">RSK World</a></p>
  <p>
    <a href="https://rskworld.in">Website</a> | 
    <a href="mailto:help@rskworld.in">Contact</a> | 
    <a href="https://github.com/rskworld/currency-exchange-api">GitHub</a>
  </p>
</div>
