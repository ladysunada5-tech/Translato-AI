from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator

app = Flask(__name__)

LANGUAGES = {
    'en': 'English', 'es': 'Spanish', 'fr': 'French', 'de': 'German',
    'ur': 'Urdu', 'hi': 'Hindi', 'ar': 'Arabic', 'zh-CN': 'Chinese (Simplified)',
    'ja': 'Japanese', 'ru': 'Russian', 'it': 'Italian', 'pt': 'Portuguese'
}

@app.route('/')
def index():
    return render_template('index.html', languages=LANGUAGES)

@app.route('/translate', methods=['POST'])
def translate():
    try:
        data = request.get_json()
        text = data.get('text')
        source_lang = data.get('source')
        target_lang = data.get('target')

        translation = GoogleTranslator(source=source_lang, target=target_lang).translate(text)
        return jsonify({'translated_text': translation})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)