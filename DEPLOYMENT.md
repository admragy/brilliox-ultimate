# Brilliox Ultimate - Production Deployment Guide

## 🚀 Quick Deployment to Vercel

### Prerequisites
```bash
npm i -g vercel
# or
yarn global add vercel
```

### Deployment Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/brilliox-ultimate.git
   cd brilliox-ultimate
   ```

2. **Deploy to Vercel**
   ```bash
   vercel --prod
   ```

3. **Access your live app**
   - Your app will be available at: `https://your-app-name.vercel.app`

### Environment Variables

Set these in Vercel dashboard:

```env
# Facebook Configuration
FACEBOOK_APP_ID=your_app_id
FACEBOOK_APP_SECRET=your_app_secret
FACEBOOK_ACCESS_TOKEN=your_access_token

# WhatsApp Configuration  
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
WHATSAPP_ACCESS_TOKEN=your_whatsapp_token

# AI Configuration
GROQ_API_KEY=your_groq_key
GEMINI_API_KEY=your_gemini_key
OPENAI_API_KEY=your_openai_key
```

### Custom Domain (Optional)

1. Go to Vercel Dashboard
2. Select your project
3. Go to Settings → Domains
4. Add your custom domain

### Monitoring

- Built-in analytics available in Vercel dashboard
- Real-time logs and performance metrics
- Automatic scaling based on traffic

### Support

For deployment issues:
- Check Vercel documentation: https://vercel.com/docs
- GitHub Issues: https://github.com/YOUR_USERNAME/brilliox-ultimate/issues