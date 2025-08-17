# 🎤 Voice-to-Voice AI Chatbot

A professional-grade voice-enabled chatbot powered by OpenAI's Whisper (Speech-to-Text) and TTS (Text-to-Speech) APIs. Features real-time voice interaction, web search capabilities, and an intelligent FAQ system with a beautiful web interface.

![Screenshot.png](img/Screenshot.png)

## 🌟 Features

### 🎙️ **Voice Interaction**
- **Speech-to-Text**: OpenAI Whisper API (99+ languages supported)
- **Text-to-Speech**: OpenAI TTS API (6 natural voice options)
- **Browser Fallback**: Built-in Web Speech API (always works)
- **Real-time Processing**: Live audio recording and playback

### 🧠 **Intelligent Response System**
- **FAQ Database**: Instant responses to common questions
- **Web Search**: DuckDuckGo integration for current information
- **Smart Routing**: Automatically chooses FAQ vs web search
- **Context Awareness**: Understands user intent

### 🎨 **Modern Web Interface**
- **Responsive Design**: Works on desktop and mobile
- **Tailwind CSS**: Beautiful, modern UI
- **Dual Input**: Voice OR text input options
- **Real-time Status**: Live processing indicators
- **Interactive Examples**: Click-to-test FAQ examples

### 🔧 **Technical Features**
- **Pure OpenAI Stack**: Professional APIs for reliability
- **Environment Security**: API keys in .env files
- **Error Handling**: Graceful fallbacks and error recovery
- **Audio Controls**: Built-in audio player with controls
- **Cross-browser**: Works in Chrome, Firefox, Safari, Edge

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API account with billing setup
- Modern web browser with microphone access

### 1. Clone & Setup
```bash
# Clone the repository
git clone <your-repo-url>
cd voice-chatbot

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Keys
Create a `.env` file in the project root:
```bash
# OpenAI API Key (required)
OPENAI_API_KEY=sk-your_openai_api_key_here

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
```

### 3. Get OpenAI API Key
1. Visit [OpenAI Platform](https://platform.openai.com/api-keys)
2. Create account and generate API key
3. **Important**: Add billing method and $5+ credit for TTS access
4. Wait 5-10 minutes for TTS access activation

### 4. Run the Application
```bash
python app.py
```

Visit: `http://localhost:5000`

## 📁 Project Structure

```
voice-chatbot/
├── app.py                 # Main Flask application
├── templates/
│   └── index.html        # Frontend interface
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables
├── README.md            # This file
└── .gitignore           # Git ignore file
```

## 🎯 Usage

### 🎤 Voice Input
1. Click the **🎤 Click to Speak** button
2. Speak your question clearly
3. Click **🛑 Stop Recording**
4. Wait for transcription and response
5. Listen to the AI response

### 💬 Text Input
1. Type your message in the text box
2. Press **Enter** or click **Send**
3. Get instant response with audio

### 📚 FAQ Examples
Click any of the colored example boxes to test:
- "What is AI?" (FAQ response)
- "Who created Python?" (FAQ response)
- "Search latest AI news" (Web search)
- "What is machine learning?" (FAQ response)

### 🌐 Web Search
Use keywords like:
- "Search latest..."
- "Current news about..."
- "Recent developments in..."
- "What's happening with..."

## 🎵 Voice Options

OpenAI TTS supports 6 different voices. To change the voice, edit `app.py`:

```python
payload = {
    "model": "tts-1",
    "input": clean_text,
    "voice": "alloy",  # Change this!
    "response_format": "mp3"
}
```

**Available voices:**
- **alloy** - Neutral, balanced (default)
- **echo** - Male, authoritative
- **fable** - Female, upbeat
- **onyx** - Male, deep
- **nova** - Female, young
- **shimmer** - Female, soft

## 💰 API Costs

### OpenAI Pricing (Very Affordable!)
- **Whisper STT**: $0.006 per minute of audio
- **TTS**: $0.015 per 1,000 characters
- **Setup**: $5 minimum credit (required for TTS access)

### Cost Examples
- **10 conversations/day**: ~$0.20/month
- **100 conversations/day**: ~$2.00/month
- **Your $5 credit**: Lasts ~250-330 conversations

## 🔧 Configuration

### FAQ Database
Add more questions in `app.py`:
```python
FAQ_DATA = {
    "your question": "your answer",
    "what is flask": "Flask is a lightweight Python web framework...",
    # Add more here
}
```

### TTS Voice Selection
Change voice in the `text_to_speech()` function:
```python
"voice": "nova"  # Choose: alloy, echo, fable, onyx, nova, shimmer
```

### Web Search Triggers
Modify search keywords in `generate_chatbot_response()`:
```python
search_keywords = ["search", "latest", "recent", "current", "news", "today"]
```

## 🐛 Troubleshooting

### ❌ "Project does not have access to model tts-1" (403 Error)
**Solution:**
1. Add billing method: https://platform.openai.com/account/billing
2. Add $5+ credit to your account
3. Wait 5-10 minutes for TTS access activation
4. Restart the Flask app

**Alternative**: Browser TTS works immediately (free!)

### ❌ "Invalid OpenAI API key" (401 Error)
**Solution:**
- Verify API key at [OpenAI Platform](https://platform.openai.com/api-keys)
- Ensure key starts with `sk-`
- Check `.env` file configuration

### ❌ "Rate limit exceeded" (429 Error)
**Solution:**
- Wait a few minutes before trying again
- OpenAI has generous limits for most users

### ❌ Microphone not working
**Solution:**
- Allow microphone permissions in browser
- Use HTTPS for production deployment
- Check browser compatibility

### ❌ No audio output
**Solution:**
- Check browser audio permissions
- Verify speakers/headphones are working
- Browser TTS fallback should always work

## 🔒 Security Notes

### For Production Deployment:
1. **Use HTTPS**: Required for microphone access
2. **Environment Variables**: Never commit API keys to git
3. **Rate Limiting**: Implement API rate limiting
4. **User Authentication**: Add user management if needed
5. **Input Validation**: Sanitize all user inputs

### .gitignore
Make sure to ignore sensitive files:
```gitignore
.env
__pycache__/
*.pyc
venv/
.DS_Store
```

## 🛠️ Development

### Adding New Features
1. **FAQ Entries**: Edit `FAQ_DATA` in `app.py`
2. **Voice Options**: Modify voice parameter in TTS function
3. **UI Changes**: Edit `templates/index.html`
4. **Search Sources**: Replace DuckDuckGo with other APIs

### Testing
```bash
# Test server status
curl http://localhost:5000/test

# Test chat endpoint
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello"}'
```

## 📱 Browser Compatibility

### ✅ Fully Supported
- Chrome 60+
- Firefox 55+
- Safari 11+
- Edge 79+

### ⚠️ Limited Support
- Internet Explorer (not recommended)
- Older mobile browsers

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup
```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
python -m pytest

# Code formatting
black app.py
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🎯 Roadmap

### Planned Features
- [ ] Conversation memory/history
- [ ] Multiple language support
- [ ] Custom wake words
- [ ] Real-time streaming responses
- [ ] Voice activity detection
- [ ] User authentication
- [ ] Mobile app version
- [ ] Docker deployment
- [ ] Cloud hosting templates

## 🙏 Acknowledgments

- **OpenAI** for Whisper and TTS APIs
- **Flask** for the web framework
- **Tailwind CSS** for the beautiful UI
- **DuckDuckGo** for web search functionality

## 📞 Support

- 🐛 **Issues**: [GitHub Issues](https://github.com/your-username/voice-chatbot/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/your-username/voice-chatbot/discussions)
- 📧 **Email**: your-email@example.com

## ⭐ Star History

If you find this project useful, please consider giving it a star! ⭐

---

**Built with ❤️ by [Mohammad Hossain]**

*A modern voice AI chatbot that brings the future of human-computer interaction to your browser.*