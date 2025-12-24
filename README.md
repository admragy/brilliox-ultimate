# 🚀 Brilliox Ultimate - Hunter Pro CRM v7.0.0

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Production%20Ready-success.svg)

**نظام CRM متقدم مدعوم بالذكاء الاصطناعي مع تكامل WhatsApp وإدارة ذكية لإعلانات Facebook**

[English](#english) | [العربية](#arabic)

</div>

---

## 🌟 المميزات الرئيسية

### 1️⃣ نظام الذكاء الاصطناعي المتقدم
- ✅ **4 نماذج ذكاء اصطناعي مجانية**:
  - 🦙 **Ollama** (محلي - مجاني 100%)
  - ⚡ **Groq** (سريع جداً - مجاني)
  - 🔷 **Google Gemini Flash** (قوي - مجاني)
  - 🤖 **OpenAI GPT** (احترافي)
- 🧠 **توجيه ذكي تلقائي** بين النماذج
- 💾 **تخزين مؤقت ذكي** للاستجابات
- 🔄 **توليد متوازٍ** لزيادة السرعة

### 2️⃣ تكامل WhatsApp المتقدم
- 📱 **4 أنماط اتصال**:
  - 🌐 **Selenium** (تلقائي - ويب)
  - 📞 **Twilio API** (رسمي)
  - 🔗 **Webhook** (مخصص)
  - 💻 **Local** (محلي)
- 📨 **إرسال جماعي** مع تأخير ذكي
- 🖼️ **دعم الوسائط** (صور، فيديو، مستندات)
- 📝 **قوالب رسائل** قابلة للتخصيص
- 📊 **إحصائيات متقدمة**

### 3️⃣ إدارة ذكية لإعلانات Facebook
- 🎯 **8 استراتيجيات يونيكورن** (Unicorn Strategies):
  1. 🎣 **Hook Creator** - صناع الانتباه
  2. 🔥 **Pain Point** - معالجة نقاط الألم
  3. 💎 **Value Proposition** - عرض القيمة
  4. 🚀 **Urgency Creator** - خلق الاستعجال
  5. 🎁 **Offer Optimizer** - تحسين العروض
  6. 👥 **Audience Matcher** - مطابقة الجمهور
  7. 📸 **Visual Selector** - اختيار المرئيات
  8. 📊 **Performance Predictor** - توقع الأداء
- 🤖 **إنشاء إعلانات بالذكاء الاصطناعي**
- 📈 **تحسين تلقائي** للأداء
- 💰 **إدارة ذكية للميزانية**

### 4️⃣ المصادقة الذكية لـ Facebook
- 🔐 **5 طرق مصادقة**:
  - OAuth 2.0
  - Access Token
  - Business Manager
  - Automated Login
  - Session Management
- 🏢 **إنشاء تلقائي** للحسابات التجارية
- 📊 **التحقق من Pixel والنطاقات**
- 🎯 **إنشاء تلقائي للحملات**

### 5️⃣ نظام التعلم الذاتي المتقدم
- 💬 **التعلم من المحادثات**
- 📊 **تحليل أداء الإعلانات**
- 🎯 **تتبع رحلة العميل**
- 🔍 **توصيات ذكية**
- 📁 **حفظ البيانات** بصيغة JSON

### 6️⃣ التوافق الشامل مع جميع المنصات
- 💻 **أنظمة التشغيل**: Windows, macOS, Linux
- 📱 **الأجهزة**: Desktop, Mobile, Tablet
- ☁️ **السحابة**: Railway, Heroku, AWS, DigitalOcean
- 🐳 **Docker** و **Docker Compose**
- 🍓 **Raspberry Pi**

---

## 🚀 التثبيت السريع

### المتطلبات
```bash
Python 3.9+
pip
Git
```

### الخطوات

#### 1. استنساخ المشروع
```bash
git clone https://github.com/YOUR_USERNAME/brilliox-ultimate.git
cd brilliox-ultimate
```

#### 2. تثبيت المكتبات
```bash
pip install -r requirements.txt
```

#### 3. إعداد البيئة
```bash
# نسخ ملف البيئة
cp .env.example .env

# تعديل الإعدادات
nano .env  # أو استخدم محرر آخر
```

#### 4. تشغيل النظام
```bash
python main.py
```

---

## 📡 الوصول إلى النظام

بعد تشغيل `python main.py`، يمكنك الوصول إلى:

- 🏠 **الصفحة الرئيسية**: http://localhost:5000
- 📱 **الواجهة المحمولة**: http://localhost:5000/mobile
- 📊 **لوحة التحكم**: http://localhost:5000/dashboard
- 📚 **وثائق API**: http://localhost:5000/docs
- 🔍 **Redoc**: http://localhost:5000/redoc

---

## 🧪 الاختبار

```bash
# تشغيل الاختبارات الشاملة
python test_hunter_pro.py
```

### نتائج الاختبار المتوقعة
- ✅ WhatsApp Integration: نجح
- ✅ Platform Compatibility: نجح
- ✅ Advanced AI: نجح (80-100%)
- ✅ Advanced Learning: نجح
- ✅ Smart Facebook Auth: نجح
- ✅ Smart Ads Management: نجح

**معدل النجاح المتوقع**: 83.3% - 100%

---

## 📁 هيكل المشروع

```
brilliox-ultimate/
├── app/
│   ├── core/
│   │   └── platform_compatibility.py      # توافق المنصات
│   ├── services/
│   │   ├── whatsapp_integration_service.py    # خدمة WhatsApp
│   │   ├── advanced_ai_service.py             # خدمة AI
│   │   ├── advanced_learning_service.py       # خدمة التعلم
│   │   ├── smart_facebook_auth_service.py     # مصادقة Facebook
│   │   └── smart_ads_management_service.py    # إدارة الإعلانات
│   ├── api/
│   ├── models/
│   └── schemas/
├── main.py                                # نقطة البداية
├── requirements.txt                       # المكتبات المطلوبة
├── .env.example                           # مثال إعدادات البيئة
├── test_hunter_pro.py                     # ملف الاختبار
└── docs/                                  # الوثائق
```

---

## 🔧 التقنيات المستخدمة

- **Backend**: Python 3.9+, FastAPI
- **AI Models**: Ollama, Groq, Google Gemini, OpenAI
- **Database**: SQLite (يمكن الترقية لـ PostgreSQL)
- **WhatsApp**: Selenium, Twilio, Webhook
- **Facebook**: Graph API, Business SDK
- **Cache**: Redis (اختياري)
- **Frontend**: HTML5, CSS3, JavaScript
- **Container**: Docker, Docker Compose

---

## 📄 الترخيص

هذا المشروع مرخص بموجب MIT License - انظر ملف [LICENSE](LICENSE) للتفاصيل.

---

## 📞 الدعم

- 📧 **البريد الإلكتروني**: support@brilliox.com
- 💬 **تليجرام**: @BrilliOxSupport
- 🌐 **الموقع**: https://brilliox.com

---

## 🎯 الإصدار

**النسخة الحالية**: v7.0.0  
**تاريخ الإصدار**: ديسمبر 2024  
**الحالة**: ✅ جاهز للإنتاج (Production Ready)

---

<div align="center">

**صُنع بـ ❤️ بواسطة فريق Brilliox**

⭐ إذا أعجبك المشروع، لا تنسَ إضافة نجمة!

</div>

---

# English

## 🚀 Brilliox Ultimate - Hunter Pro CRM v7.0.0

**Advanced AI-Powered CRM with WhatsApp Integration and Smart Facebook Ads Management**

### ✨ Key Features

1. **Advanced AI System** - 4 free AI models (Ollama, Groq, Gemini, OpenAI)
2. **WhatsApp Integration** - 4 connection modes with bulk messaging
3. **Smart Facebook Ads** - 8 Unicorn Strategies with AI optimization
4. **Smart Authentication** - 5 Facebook authentication methods
5. **Self-Learning System** - Learn from conversations and ad performance
6. **Multi-Platform Support** - Windows, macOS, Linux, Docker, Cloud, Raspberry Pi

### 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/brilliox-ultimate.git
cd brilliox-ultimate

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
nano .env

# Run the application
python main.py
```

### 📡 Access Points

- Homepage: http://localhost:5000
- Mobile UI: http://localhost:5000/mobile
- Dashboard: http://localhost:5000/dashboard
- API Docs: http://localhost:5000/docs

### 📄 License

MIT License - See [LICENSE](LICENSE) file for details

### 📞 Support

- Email: support@brilliox.com
- Telegram: @BrilliOxSupport
- Website: https://brilliox.com

---

**Version**: v7.0.0  
**Status**: ✅ Production Ready  
**Last Updated**: December 2024