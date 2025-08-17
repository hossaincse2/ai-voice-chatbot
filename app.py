from flask import Flask, request, jsonify, render_template
import requests
import json
import os
from datetime import datetime
import base64
import io
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# OpenAI API configuration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', "your_openai_api_key_here")
OPENAI_TTS_URL = "https://api.openai.com/v1/audio/speech"
OPENAI_STT_URL = "https://api.openai.com/v1/audio/transcriptions"

# FAQ Database
FAQ_DATA = {
    "what is ai": "AI stands for Artificial Intelligence, the simulation of human intelligence by machines.",
    "who created python": "Python was created by Guido van Rossum in 1991.",
    "what is machine learning": "Machine Learning is a subset of AI that enables computers to learn and improve from experience without being explicitly programmed.",
    "what is the capital of france": "The capital of France is Paris.",
    "how does the internet work": "The Internet works through a global network of interconnected computers that communicate using standardized protocols.",
    "what is flask": "Flask is a lightweight Python web framework used for building web applications and APIs.",
    "what is python": "Python is a high-level, interpreted programming language known for its simplicity and readability.",
    "hello": "Hello! I'm your voice assistant. How can I help you today?",
    "hi": "Hi there! What would you like to know?",
    "how are you": "I'm doing great, thank you! I'm here to help answer your questions.",
    "what is javascript": "JavaScript is a programming language that enables interactive web pages and is an essential part of web applications.",
    "what is html": "HTML (HyperText Markup Language) is the standard markup language for creating web pages.",
    "what is css": "CSS (Cascading Style Sheets) is a language used for describing the presentation of a document written in HTML."
}


def search_faq(query):
    """Search FAQ for matching questions"""
    query_lower = query.lower().strip()

    # Direct match
    if query_lower in FAQ_DATA:
        return FAQ_DATA[query_lower]

    # Partial match
    for faq_question, faq_answer in FAQ_DATA.items():
        if query_lower in faq_question or faq_question in query_lower:
            return faq_answer

    return None


def web_search(query):
    """Perform web search using DuckDuckGo API"""
    try:
        # Using DuckDuckGo Instant Answer API (free)
        url = f"https://api.duckduckgo.com/"
        params = {
            'q': query,
            'format': 'json',
            'no_redirect': '1',
            'no_html': '1',
            'skip_disambig': '1'
        }

        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        # Try to get a meaningful answer
        if data.get('Abstract'):
            return data['Abstract']
        elif data.get('Definition'):
            return data['Definition']
        elif data.get('Answer'):
            return data['Answer']
        elif data.get('RelatedTopics') and len(data['RelatedTopics']) > 0:
            first_topic = data['RelatedTopics'][0]
            if 'Text' in first_topic:
                return first_topic['Text']

        return f"I searched for '{query}' but couldn't find a clear answer. Could you try rephrasing your question?"

    except Exception as e:
        return f"Sorry, I couldn't search the web right now. Error: {str(e)}"


def speech_to_text(audio_data):
    """Convert speech to text using OpenAI Whisper API"""

    # Check if API key is configured
    if OPENAI_API_KEY == "your_openai_api_key_here" or not OPENAI_API_KEY:
        return "STT Error: OpenAI API key not configured. Please add your key to .env file."

    try:
        headers = {
            "Authorization": f"Bearer {OPENAI_API_KEY}",
        }

        # Prepare the file for OpenAI API
        files = {
            'file': ('audio.webm', audio_data, 'audio/webm'),
            'model': (None, 'whisper-1'),
            'response_format': (None, 'json')
        }

        response = requests.post(OPENAI_STT_URL, headers=headers, files=files, timeout=30)

        if response.status_code == 200:
            result = response.json()
            if 'text' in result:
                return result['text']
            else:
                return 'Could not transcribe audio - no text in response'
        elif response.status_code == 401:
            return "STT Error: Invalid OpenAI API key. Please check your key."
        elif response.status_code == 429:
            return "STT Error: Rate limit exceeded. Please try again in a moment."
        else:
            return f"STT Error: {response.status_code} - {response.text[:100]}"

    except Exception as e:
        return f"STT Error: {str(e)}"


def text_to_speech(text):
    """Convert text to speech using OpenAI TTS API with browser fallback"""

    # Check if OpenAI API key is configured
    if OPENAI_API_KEY == "your_openai_api_key_here" or not OPENAI_API_KEY:
        print("TTS Error: OpenAI API key not configured")
        return None

    # Limit text length and clean it
    clean_text = text[:4000].strip()  # OpenAI allows up to 4096 characters
    if not clean_text:
        return None

    try:
        print("Using OpenAI TTS API...")

        headers = {
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "tts-1",  # or "tts-1-hd" for higher quality
            "input": clean_text,
            "voice": "alloy",  # Options: alloy, echo, fable, onyx, nova, shimmer
            "response_format": "mp3"
        }

        response = requests.post(OPENAI_TTS_URL, headers=headers, json=payload, timeout=30)

        if response.status_code == 200 and len(response.content) > 1000:
            audio_base64 = base64.b64encode(response.content).decode('utf-8')
            print("✅ OpenAI TTS Success!")
            return audio_base64
        elif response.status_code == 401:
            print("❌ OpenAI TTS Error: Invalid API key")
            print("🔗 Check your API key at: https://platform.openai.com/api-keys")
        elif response.status_code == 403:
            error_details = response.json() if response.headers.get('content-type', '').startswith(
                'application/json') else {}
            error_message = error_details.get('error', {}).get('message', 'Access denied')
            print(f"❌ OpenAI TTS Error: {error_message}")
            if "does not have access to model" in error_message:
                print("🔧 SOLUTION: Your OpenAI account doesn't have TTS access yet!")
                print("💳 1. Add billing method: https://platform.openai.com/account/billing")
                print("💰 2. Add at least $5 credit to your account")
                print("⏰ 3. Wait 5-10 minutes for access to activate")
                print("🆓 4. Or use browser TTS (free alternative)")
        elif response.status_code == 429:
            print("❌ OpenAI TTS Error: Rate limit exceeded - try again in a moment")
        elif response.status_code == 402:
            print("❌ OpenAI TTS Error: Insufficient credits")
            print("💳 Add credits at: https://platform.openai.com/account/billing")
        else:
            print(f"❌ OpenAI TTS failed: {response.status_code} - {response.text[:200]}")

    except Exception as e:
        print(f"❌ OpenAI TTS error: {str(e)}")

    print("🔊 Using browser TTS fallback (always works!)")
    return None


def generate_chatbot_response(user_input):
    """Generate chatbot response using FAQ, web search, or default logic"""

    # Step 1: Check FAQ
    faq_response = search_faq(user_input)
    if faq_response:
        return faq_response, "faq"

    # Step 2: Check if user wants web search (keywords like "search", "latest", "recent", "current")
    search_keywords = ["search", "latest", "recent", "current", "news", "today", "now", "what's happening",
                       "tell me about"]
    should_search = any(keyword in user_input.lower() for keyword in search_keywords)

    if should_search or len(user_input.split()) > 5:  # Longer queries might need web search
        web_response = web_search(user_input)
        return web_response, "web_search"

    # Step 3: Default responses
    default_responses = [
        "That's an interesting question! You might want to search for more recent information about that.",
        "I don't have specific information about that in my FAQ. Would you like me to search the web for current information?",
        "I'm not sure about that. Try asking me something from my FAQ, or use keywords like 'search' or 'latest' for web results.",
        "I can help you with basic questions or search the web for recent information. What would you like to know?"
    ]

    # Simple response selection based on input length
    response_index = len(user_input) % len(default_responses)
    return default_responses[response_index], "default"


@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')


@app.route('/speech-to-text', methods=['POST'])
def handle_speech_to_text():
    """Handle speech-to-text conversion"""
    try:
        if 'audio' not in request.files:
            return jsonify({'success': False, 'error': 'No audio file provided'})

        audio_file = request.files['audio']
        audio_data = audio_file.read()

        # Convert speech to text
        transcribed_text = speech_to_text(audio_data)

        return jsonify({
            'success': True,
            'text': transcribed_text
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/chat', methods=['POST'])
def handle_chat():
    """Handle chat message processing"""
    try:
        data = request.get_json()
        user_message = data.get('message', '')

        if not user_message:
            return jsonify({'success': False, 'error': 'No message provided'})

        # Generate chatbot response
        response, source_type = generate_chatbot_response(user_message)

        return jsonify({
            'success': True,
            'response': response,
            'source_type': source_type
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/text-to-speech', methods=['POST'])
def handle_text_to_speech():
    """Handle text-to-speech conversion"""
    try:
        data = request.get_json()
        text = data.get('text', '')

        if not text:
            return jsonify({'success': False, 'error': 'No text provided'})

        # Convert text to speech
        audio_base64 = text_to_speech(text)

        if audio_base64:
            return jsonify({
                'success': True,
                'audio': audio_base64
            })
        else:
            return jsonify({'success': False, 'error': 'TTS conversion failed'})

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/test')
def test():
    """Test endpoint to check if server is running"""
    return jsonify({
        'status': 'Server is running!',
        'endpoints': [
            '/ - Main page',
            '/speech-to-text - STT conversion',
            '/chat - Chat processing',
            '/text-to-speech - TTS conversion',
            '/test - This test endpoint'
        ]
    })


if __name__ == '__main__':
    print("🎤 Voice-to-Voice Chatbot Starting...")
    print("🤖 Powered by OpenAI Whisper (STT) + OpenAI TTS")

    # Check API configuration
    openai_configured = OPENAI_API_KEY != "your_openai_api_key_here" and OPENAI_API_KEY

    if not openai_configured:
        print("⚠️  WARNING: OpenAI API key not configured!")
        print("📝 Please create a .env file with:")
        print("   OPENAI_API_KEY=your_openai_key_here")
        print("🔗 Get your API key: https://platform.openai.com/api-keys")
        print("💰 Note: Requires billing setup for TTS access")
    else:
        print("✅ OpenAI API key configured")
        print("🎵 TTS: OpenAI TTS API (requires billing)")
        print("🎤 STT: OpenAI Whisper API")
        print("💡 If TTS fails, browser TTS will be used automatically")
        print("")
        print("🔧 If you get 'access denied' errors:")
        print("   1. Add billing: https://platform.openai.com/account/billing")
        print("   2. Add $5+ credit to activate TTS access")
        print("   3. Wait 5-10 minutes for activation")

    print("🌐 Visit: http://localhost:5000")
    print("🧪 Test: http://localhost:5000/test")

    # Create templates directory if it doesn't exist
    if not os.path.exists('templates'):
        os.makedirs('templates')
        print("📁 Created templates directory")

    app.run(debug=True, host='0.0.0.0', port=5000)