# ⚛️ POSITRON VIVEK - AI Astronomy Educator

An intelligent chatbot that teaches astronomy in **Hinglish** (Hindi + English mix) with real-time voice responses. Built with Streamlit and powered by Groq's free API.

## 🌟 Features

- 🤖 **AI Astronomy Educator** - Ask anything about space, stars, black holes, etc.
- 🔊 **Voice Responses** - Listen to Positron Vivek explain in Hinglish
- 📝 **Text & Voice** - Type questions or use quick question buttons
- 🚀 **Fast & Free** - Powered by Groq's unlimited free API
- 🌙 **Dark Theme** - Beautiful astronomy-themed dark UI
- ⭐ **Quick Questions** - Pre-made questions about black holes, Big Bang, dark matter

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip or conda
- Free Groq API key (from https://console.groq.com/keys)

### Local Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/positron-vivek.git
cd positron-vivek
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup environment variables**
```bash
cp .env.example .env
# Edit .env and add your Groq API key
```

5. **Run the app**
```bash
streamlit run project1.py
```

The app will open at `http://localhost:8501`

## 🎯 How to Use

1. **Type a question** → "Black hole kya hai?" or "Big Bang batao"
2. **Click Send** → Positron Vivek thinks and responds
3. **Enable voice** → Toggle 🔊 in sidebar to hear the response
4. **Adjust speed** → Use the slider to control speaking speed
5. **Use quick buttons** → Click pre-made questions for instant answers

## 🔑 Getting Your Groq API Key

1. Go to https://console.groq.com/keys
2. Sign up for free
3. Generate new API key
4. Copy the key and paste in `.env` file

**Free Tier:** Unlimited requests, no quota!

## 📦 Deployment Options

### Deploy on Streamlit Cloud (FREE)

1. **Push to GitHub** (see sections below)
2. Go to https://streamlit.io/cloud
3. Click "New app"
4. Select your repository and branch
5. Set environment variables in Streamlit Cloud settings
6. Deploy!

### Deploy on Hugging Face Spaces (FREE)

1. Create account at https://huggingface.co
2. Create new Space with "Docker" as runtime
3. Upload your code
4. Set `GROQ_API_KEY` in Space secrets
5. Space will auto-deploy

### Deploy with Docker

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY project1.py .
CMD ["streamlit", "run", "project1.py"]
```

## 📤 Upload to GitHub

### Step 1: Create GitHub Repository
1. Go to https://github.com/new
2. Repository name: `positron-vivek`
3. Description: "AI Astronomy Educator with Voice"
4. Choose Public
5. Click "Create repository"

### Step 2: Initialize Git (If not already done)
```bash
cd /path/to/vivek20feb.py
git init
git config user.name "Your Name"
git config user.email "your.email@gmail.com"
```

### Step 3: Add Files
```bash
git add .
git status  # Verify .env is NOT included (should be in .gitignore)
```

### Step 4: First Commit
```bash
git commit -m "Initial commit: Positron Vivek AI Astronomy Chatbot"
```

### Step 5: Add Remote & Push
```bash
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/positron-vivek.git
git push -u origin main
```

**Note:** You need a GitHub personal access token or SSH key instead of password:
- Create token: https://github.com/settings/tokens
- Choose "repo" scope
- Use token as password when prompted

## 🔒 Security

- **Never commit `.env` file** - It's in .gitignore ✅
- **Never share API keys** - Use environment variables
- **Use secrets in deployment** - Set via platform UI, not in code
- **Rotate keys regularly** - Good security practice

## 📝 Project Structure

```
positron-vivek/
├── project1.py          # Main Streamlit app
├── requirements.txt     # Python dependencies
├── .env.example         # Environment template
├── .gitignore           # Git ignore patterns
├── .streamlit/
│   └── config.toml      # Streamlit configuration
└── README.md            # This file
```

## 🛠️ Troubleshooting

**Error: GROQ_API_KEY not found**
- Make sure `.env` file exists with your API key
- Run: `cp .env.example .env` and add your key

**No audio playing**
- Check if voice toggle is enabled in sidebar
- Try refreshing the page
- Ensure internet connection (uses gTTS)

**App crashes on startup**
- Verify all dependencies: `pip install -r requirements.txt`
- Check Python version is 3.8+

## 🤝 Contributing

Feel free to fork and improve! Some ideas:
- Add more languages
- Include space images
- Add quiz mode
- Science articles

## 📄 License

MIT License - Feel free to use for personal or commercial projects

## 🌐 Live Demo

- **Streamlit Cloud:** [Coming Soon]
- **Hugging Face Spaces:** [Coming Soon]

## 📞 Support

For issues or questions:
1. Check the GitHub Issues
2. Review the code comments
3. Test with example questions

## 🚀 Future Improvements

- [ ] Multi-language support
- [ ] Space images with responses
- [ ] Quiz/test mode
- [ ] Voice input (microphone)
- [ ] Save conversation history
- [ ] User accounts & history
- [ ] Mobile app

---

**Made with ❤️ by Vivek | Powered by Groq AI**
