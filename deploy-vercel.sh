#!/bin/bash

# 🚀 Vercel Deployment Script for Brilliox Ultimate v7.0.0
# Automated deployment to Vercel platform

echo "🚀 BRILLIOX ULTIMATE - VERCEL DEPLOYMENT"
echo "========================================"
echo ""

# Check if Vercel CLI is installed
if ! command -v vercel &> /dev/null; then
    echo "❌ Vercel CLI is not installed"
    echo ""
    echo "Install Vercel CLI:"
    echo "npm i -g vercel"
    echo "# or"
    echo "yarn global add vercel"
    echo ""
    exit 1
fi

echo "✅ Vercel CLI is installed"

# Login to Vercel
echo "🔐 Logging in to Vercel..."
vercel login

# Deploy to Vercel
echo "🚀 Deploying to Vercel..."
vercel --prod

echo ""
echo "✅ Deployment completed!"
echo "🌐 Your app is now live on Vercel"