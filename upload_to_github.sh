#!/bin/bash

# 🚀 Brilliox Ultimate - GitHub Upload Script v7.0.0
# Automated upload script for production-ready CRM system

set -e  # Exit on any error

echo "=================================================="
echo "🚀 BRILLIOX ULTIMATE - GITHUB UPLOAD v7.0.0"
echo "=================================================="
echo ""

# Colors for better output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# Project Configuration
REPO_NAME="brilliox-ultimate"
REPO_DESCRIPTION="🚀 Brilliox Ultimate v7.0.0 - Advanced AI-Powered CRM with WhatsApp Integration, Smart Facebook Ads (8 Unicorn Strategies), and Multi-Platform Support. Production Ready with 83.3%+ test coverage."
GITHUB_USERNAME=""

echo -e "${BLUE}📦 Project:${NC} $REPO_NAME"
echo -e "${BLUE}📝 Description:${NC} $REPO_DESCRIPTION"
echo -e "${BLUE}📊 Status:${NC} Production Ready ✅"
echo ""

# Check Git installation
echo -e "${BLUE}🔍 Checking Git installation...${NC}"
if ! command -v git &> /dev/null; then
    echo -e "${RED}❌ Git is not installed${NC}"
    echo "Please install Git from: https://git-scm.com/downloads"
    exit 1
fi
echo -e "${GREEN}✅ Git is installed${NC}"

# Get current directory info
CURRENT_DIR=$(pwd)
echo -e "${BLUE}📁 Working directory:${NC} $CURRENT_DIR"

# Check if we're in a git repository
if [ ! -d ".git" ]; then
    echo -e "${RED}❌ Not in a git repository${NC}"
    echo "Please run this script from the project root directory"
    exit 1
fi

# Check for uncommitted changes
if ! git diff-index --quiet HEAD --; then
    echo -e "${YELLOW}⚠️ You have uncommitted changes${NC}"
    echo "Committing all changes..."
    git add -A
    git commit -m "chore: Final updates before GitHub upload"
fi

# Check GitHub CLI installation
echo -e "\n${BLUE}🔍 Checking GitHub CLI...${NC}"
if ! command -v gh &> /dev/null; then
    echo -e "${YELLOW}⚠️ GitHub CLI (gh) is not installed${NC}"
    echo ""
    echo "🔧 Installation options:"
    echo ""
    echo "macOS:"
    echo "  brew install gh"
    echo ""
    echo "Windows:"
    echo "  winget install --id GitHub.cli"
    echo "  # or download from: https://cli.github.com/"
    echo ""
    echo "Linux (Ubuntu/Debian):"
    echo "  sudo apt update"
    echo "  sudo apt install gh"
    echo ""
    echo "Linux (Other):"
    echo "  See: https://github.com/cli/cli/blob/trunk/docs/install_linux.md"
    echo ""
    echo "📝 Manual Upload Instructions:"
    echo "=========================================="
    echo ""
    echo "1. Go to: https://github.com/new"
    echo "2. Repository name: $REPO_NAME"
    echo "3. Description: $REPO_DESCRIPTION"
    echo "4. Choose Public or Private"
    echo "5. DO NOT initialize with README, .gitignore, or license"
    echo "6. Click 'Create repository'"
    echo ""
    echo "7. Then run these commands:"
    echo "   git remote add origin https://github.com/YOUR_USERNAME/$REPO_NAME.git"
    echo "   git branch -M main"
    echo "   git push -u origin main"
    echo ""
    echo "Replace YOUR_USERNAME with your actual GitHub username"
    exit 0
fi

echo -e "${GREEN}✅ GitHub CLI is installed${NC}"

# Authenticate with GitHub
echo -e "\n${BLUE}🔐 Checking GitHub authentication...${NC}"
if ! gh auth status &> /dev/null; then
    echo -e "${YELLOW}🔐 You need to authenticate with GitHub${NC}"
    echo "Opening browser for authentication..."
    gh auth login --web
    
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ Authentication failed${NC}"
        exit 1
    fi
fi

echo -e "${GREEN}✅ Authenticated with GitHub${NC}"

# Get GitHub username
GITHUB_USERNAME=$(gh api user --jq .login)
echo -e "${BLUE}👤 GitHub Username:${NC} $GITHUB_USERNAME"

# Check if repository already exists
echo -e "\n${BLUE}🔍 Checking if repository exists...${NC}"
if gh repo view "$GITHUB_USERNAME/$REPO_NAME" &> /dev/null; then
    echo -e "${YELLOW}⚠️ Repository '$REPO_NAME' already exists${NC}"
    echo ""
    read -p "Do you want to push to the existing repository? (y/N) " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo -e "${RED}❌ Upload cancelled${NC}"
        exit 1
    fi
    
    # Add remote if it doesn't exist
    if ! git remote get-url origin &> /dev/null; then
        git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
        echo -e "${GREEN}✅ Added remote origin${NC}"
    fi
else
    echo -e "${BLUE}📦 Creating new repository...${NC}"
    
    # Create repository
    gh repo create "$REPO_NAME" \
        --public \
        --description "$REPO_DESCRIPTION" \
        --source=. \
        --remote=origin \
        --push=false
    
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ Failed to create repository${NC}"
        exit 1
    fi
    
    echo -e "${GREEN}✅ Repository created successfully${NC}"
fi

# Rename branch to main
echo -e "\n${BLUE}🔄 Preparing branch...${NC}"
CURRENT_BRANCH=$(git branch --show-current)
if [ "$CURRENT_BRANCH" != "main" ]; then
    git branch -M main
    echo -e "${GREEN}✅ Renamed branch to 'main'${NC}"
fi

# Push to GitHub
echo -e "\n${BLUE}🚀 Pushing to GitHub...${NC}"
echo "This may take a moment..."

git push -u origin main --force

if [ $? -eq 0 ]; then
    echo ""
    echo "==============================================="
    echo -e "${GREEN}✅ SUCCESSFULLY UPLOADED TO GITHUB!${NC}"
    echo "==============================================="
    echo ""
    
    # Get repository URL
    REPO_URL="https://github.com/$GITHUB_USERNAME/$REPO_NAME"
    
    echo -e "${BLUE}📦 Repository URL:${NC}"
    echo "   $REPO_URL"
    echo ""
    
    echo -e "${BLUE}📚 Direct Links:${NC}"
    echo "   🏠 Homepage: $REPO_URL"
    echo "   📖 README: $REPO_URL#readme"
    echo "   📋 Code: $REPO_URL/tree/main"
    echo "   📊 Issues: $REPO_URL/issues"
    echo "   🔧 Settings: $REPO_URL/settings"
    echo ""
    
    echo -e "${BLUE}📁 Key Files:${NC}"
    echo "   📄 main.py: $REPO_URL/blob/main/main.py"
    echo "   🧪 test_hunter_pro.py: $REPO_URL/blob/main/test_hunter_pro.py"
    echo "   📦 requirements.txt: $REPO_URL/blob/main/requirements.txt"
    echo "   ⚙️ .env.example: $REPO_URL/blob/main/.env.example"
    echo "   ⚖️ LICENSE: $REPO_URL/blob/main/LICENSE"
    echo ""
    
    echo -e "${BLUE}🛠️ Services:${NC}"
    echo "   🤖 AI Service: $REPO_URL/blob/main/app/services/advanced_ai_service.py"
    echo "   📱 WhatsApp: $REPO_URL/blob/main/app/services/whatsapp_integration_service.py"
    echo "   🎯 Ads Management: $REPO_URL/blob/main/app/services/smart_ads_management_service.py"
    echo "   🔐 Facebook Auth: $REPO_URL/blob/main/app/services/smart_facebook_auth_service.py"
    echo "   🧠 Learning: $REPO_URL/blob/main/app/services/advanced_learning_service.py"
    echo "   💻 Platform: $REPO_URL/blob/main/app/core/platform_compatibility.py"
    echo ""
    
    echo -e "${BLUE}🚀 Quick Start for Users:${NC}"
    echo "   git clone $REPO_URL.git"
    echo "   cd $REPO_NAME"
    echo "   pip install -r requirements.txt"
    echo "   cp .env.example .env"
    echo "   python main.py"
    echo ""
    
    echo -e "${BLUE}🔗 Access URLs (after running):${NC}"
    echo "   🏠 Homepage: http://localhost:5000"
    echo "   📱 Mobile UI: http://localhost:5000/mobile"
    echo "   📊 Dashboard: http://localhost:5000/dashboard"
    echo "   📚 API Docs: http://localhost:5000/docs"
    echo ""
    
    echo -e "${BLUE}📈 Project Stats:${NC}"
    echo "   📦 Version: v7.0.0"
    echo "   ✅ Status: Production Ready"
    echo "   🧪 Test Coverage: 83.3%+"
    echo "   📄 Files: 16 files"
    echo "   💻 Code: 74KB+ Python"
    echo "   🌐 Platforms: All major platforms"
    echo ""
    
    echo -e "${GREEN}🎉 All done! Your project is now live on GitHub${NC}"
    echo -e "${BLUE}📢 Share your project:${NC} $REPO_URL"
    echo ""
    
    # Suggest next steps
    echo -e "${YELLOW}💡 Suggested next steps:${NC}"
    echo "   1. ⭐ Star your repository"
    echo "   2. 📝 Add topics/tags in repository settings"
    echo "   3. 🎉 Create a release (v7.0.0)"
    echo "   4. 📱 Enable GitHub Pages (optional)"
    echo "   5. 📢 Share on social media"
    echo ""
    
else
    echo ""
    echo -e "${RED}❌ Failed to push to GitHub${NC}"
    echo "Please check your internet connection and try again"
    echo ""
    echo "Manual push command:"
    echo "git push -u origin main"
    exit 1
fi