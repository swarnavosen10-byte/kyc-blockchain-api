#!/bin/bash

# Production startup script for KYC Blockchain API

echo "🚀 Starting KYC + Blockchain API..."

# Create necessary directories
mkdir -p uploads/aadhaar uploads/pan uploads/selfie uploads/temp
mkdir -p wallets kyc_json

# Set default port if not specified
export PORT=${PORT:-8000}

# Check if MongoDB is accessible
echo "📊 Checking MongoDB connection..."
python -c "from database import users; print('✅ MongoDB connected')" || echo "⚠️ MongoDB not available, using fallback"

# Start the server
echo "🌐 Starting server on port $PORT..."
uvicorn final_kyc_api:app \
    --host 0.0.0.0 \
    --port $PORT \
    --workers 4 \
    --log-level info \
    --access-log \
    --no-use-colors

