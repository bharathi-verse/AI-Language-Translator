
import gradio as gr
import requests

LANGUAGES = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Telugu": "te",
    "Malayalam": "ml",
    "Kannada": "kn",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

def translate(text, source, target):
    if not text.strip():
        return "Please enter some text."

    try:
        url = "https://api.mymemory.translated.net/get"
        params = {
            "q": text,
            "langpair": f"{LANGUAGES[source]}|{LANGUAGES[target]}"
        }

        response = requests.get(
            url, params=params, timeout=20
        )
        response.raise_for_status()
        data = response.json()

        if data["responseStatus"] != 200:
            return "Translation failed. Please try again."

        return data["responseData"]["translatedText"]

    except requests.RequestException:
        return "Network error. Please check your internet."

with gr.Blocks(theme=gr.themes.Soft()) as app:
    gr.Markdown("# 🌍 AI Language Translator")
    gr.Markdown("Translate text between multiple languages.")

    source = gr.Dropdown(
        list(LANGUAGES.keys()),
        value="English",
        label="Source Language"
    )

    target = gr.Dropdown(
        list(LANGUAGES.keys()),
        value="Tamil",
        label="Target Language"
    )

    text = gr.Textbox(
        lines=5,
        label="Enter Your Text",
        placeholder="Type your text here..."
    )

    button = gr.Button("Translate", variant="primary")

    result = gr.Textbox(
        lines=5,
        label="Translated Text"
    )

    button.click(
        translate,
        inputs=[text, source, target],
        outputs=result
    )

app.launch()
