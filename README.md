# KYC + Blockchain Verification System 🔐

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

## 🚀 Features

- **Automated KYC Verification**: Upload Aadhaar, PAN, and selfie for instant verification
- **Blockchain Integration**: Ethereum wallet creation and KYC hash storage
- **Face Matching**: Selfie verification with document photos
- **Deepfake Detection**: Advanced image authenticity checks
- **OCR Processing**: Automatic document text extraction
- **MongoDB Storage**: Secure database for verified records
- **REST API**: FastAPI with Swagger UI documentation

## 📋 Quick Start

### Local Development

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start MongoDB (Windows)
net start MongoDB

# 3. Run server
python -m uvicorn final_kyc_api:app --reload --port 8000

# 4. Access Swagger UI
# http://localhost:8000/docs
```

### Docker Deployment

```bash
# Build and run
docker build -t kyc-api .
docker run -p 8000:8000 -e MONGODB_URI="your-uri" kyc-api
```

### Cloud Deployment (Render - Free)

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

## 🔧 API Endpoints

### KYC Verification
- `POST /kyc-verify` - Upload documents for verification
- `GET /get-kyc/{email}` - Retrieve KYC data

### Blockchain
- `POST /api/blockchain/wallet/new` - Create Ethereum wallet
- `POST /api/blockchain/kyc/store` - Store KYC hash on blockchain
- `GET /api/blockchain/kyc/verify/{email}` - Verify KYC on blockchain
- `GET /api/blockchain/records/{email}` - Get blockchain transaction history

### System
- `GET /health` - Health check
- `GET /api/blockchain/status` - Blockchain status

## 📊 Example Usage

### 1. Create Wallet
```bash
curl -X POST "http://localhost:8000/api/blockchain/wallet/new?email=user@example.com"
```

### 2. Verify KYC
```bash
curl -X POST "http://localhost:8000/kyc-verify" \
  -F "aadhaar=@aadhaar.jpg" \
  -F "pan=@pan.jpg" \
  -F "selfie=@selfie.jpg" \
  -F "email=user@example.com"
```

### 3. Store on Blockchain
```bash
curl -X POST "http://localhost:8000/api/blockchain/kyc/store?email=user@example.com&aadhaar=123456789012&pan=ABCDE1234F&dob=01/01/1990"
```

## 🛠️ Environment Variables

```env
MONGODB_URI=mongodb://localhost:27017  # Or MongoDB Atlas URI
PORT=8000
ENVIRONMENT=development
```

## 📁 Project Structure

```
KYC/
├── final_kyc_api.py          # Main FastAPI application
├── simple_blockchain.py       # Blockchain implementation
├── database.py                # MongoDB connection
├── ocr_check.py              # OCR processing
├── face_match_selfie.py      # Face matching
├── deepfake_detection.py     # Deepfake detection
├── requirements.txt          # Python dependencies
├── Dockerfile                # Docker configuration
├── render.yaml               # Render deployment config
└── DEPLOYMENT.md             # Deployment guide
```

## 🔒 Security Features

- CORS enabled for cross-origin requests
- File type validation
- MongoDB connection with fallback
- Blockchain hash verification
- Secure wallet generation

## 📦 Dependencies

- FastAPI 0.128.0
- Uvicorn 0.40.0
- PyMongo 4.10.1
- OpenCV 4.10.0.84
- web3 7.7.0
- eth-account 0.14.0

## 🌐 Live Demo

Access the live API at: [Your Render URL]/docs

## 📄 License

MIT License

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Open pull request

## 📞 Support

- Documentation: `/docs` endpoint
- Health Check: `/health` endpoint
- Issues: GitHub Issues

---

**Built with FastAPI, Blockchain, and MongoDB**
