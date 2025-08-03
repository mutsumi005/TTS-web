import gradio as gr
import base64
from fish_speech.i18n import i18n

def img_to_base64_str(img_path):
    with open(img_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

tts_img_b64 = img_to_base64_str("TTS.jpg")

HEADER_MD_ZH = f"""
<div style="display:flex; align-items:center; gap:15px;">
    <img src="data:image/jpeg;base64,{tts_img_b64}" style="height:40px;">
    <h1 style="margin:0;">泰雅爾語語音生成</h1>
</div>
<div style="margin-top:10px; font-size:16px; line-height:1.4;">
    <p>{i18n("泰雅爾語測試範例")}</p>
    <p>{i18n("Miyan qaniy qu binkgan bbinkesan na Yesu:Yesu Kristo ga kinbahan na Tabite, Tabite ga kinbahan na Aburaham.")}</p>
    <p>{i18n("Aburaham ga yaba na Isak; Isak ga yaba na Yakob; Yakob ga yaba na Yuta ki mmtswe nya mlikuy.")}</p>
    <p>{i18n("Babaw nqu kyapun rasun squ qalang Babilon lga, plqyun ni Yehoyacin qu Seltiyel; Seltiyel ga yaba na Zerubabel;")}</p>
</div>
"""

HEADER_MD_EN = f"""
<div style="display:flex; align-items:center; gap:15px;">
    <img src="data:image/jpeg;base64,{tts_img_b64}" style="height:40px;">
    <h1 style="margin:0;">Atayal Language TTS (Text to Speech)</h1>
</div>
<div style="margin-top:10px; font-size:16px; line-height:1.4;">
    <p>{i18n("Atayal Language Sample Text")}</p>
    <p>{i18n("Miyan qaniy qu binkgan bbinkesan na Yesu:Yesu Kristo ga kinbahan na Tabite, Tabite ga kinbahan na Aburaham.")}</p>
    <p>{i18n("Aburaham ga yaba na Isak; Isak ga yaba na Yakob; Yakob ga yaba na Yuta ki mmtswe nya mlikuy.")}</p>
    <p>{i18n("Babaw nqu kyapun rasun squ qalang Babilon lga, plqyun ni Yehoyacin qu Seltiyel; Seltiyel ga yaba na Zerubabel;")}</p>
</div>
"""

TEXTBOX_PLACEHOLDER_ZH = "請輸入文字"
TEXTBOX_PLACEHOLDER_EN = "Put your text here."

FOOTER_ZH = """
<div style="padding:10px 0; border-top:1px solid #ccc; font-size:14px; color:#333;">
    <div>系統開發：李偉源 / 徐嘉連</div>
    <div>電子郵件：alien@csie.fju.edu.tw</div>
    <br>
    <div style="font-size:18px;">
        <a href="https://www.csie.fju.edu.tw" target="_blank" style="text-decoration:none; color:#333;">知識工程實驗室</a>
    </div>
    <div>
        <a href="https://www.csie.fju.edu.tw" target="_blank" style="text-decoration:none; color:#333;">知識工程實驗室 / Knowledge Engineering Lab</a>
    </div>
    <h3>致謝</h3>
    <p style="font-weight:normal;">特別感謝錦繡台灣語言協會（Formosa Languages Association）提供寶貴的泰雅語語音資料，使本系統得以順利開發。</p>
</div>
"""

FOOTER_EN = """
<div style="padding:10px 0; border-top:1px solid #ccc; font-size:14px; color:#333;">
    <div>System Design: Wei-Yuan Li / Jia-Lien Hsu</div>
    <div>Email: alien@csie.fju.edu.tw</div>
    <br>
    <div style="font-size:18px;">
        <a href="https://www.csie.fju.edu.tw" target="_blank" style="text-decoration:none; color:#333;">Knowledge Engineering Lab</a>
    </div>
    <h3>Acknowledgements</h3>
    <p style="font-weight:normal;">Special thanks to the Formosa Languages Association for providing valuable Atayal speech data, which enabled the successful development of this system.</p>
</div>
"""

custom_css = """
.radio-white-bg label {
    background-color: white !important;
    color: black !important;
    border: 1.5px solid #ccc !important;
    border-radius: 9999px !important;
    padding: 0.4rem 1rem 0.4rem 2.2rem !important;
    margin: 2px !important;
    cursor: pointer !important;
    position: relative !important;
    font-weight: normal !important;
}
.radio-white-bg input[type="radio"] {
    display: none !important;
}
.radio-white-bg label::before {
    content: "";
    position: absolute;
    left: 0.8rem;
    top: 50%;
    transform: translateY(-50%);
    height: 14px;
    width: 14px;
    border-radius: 50%;
    border: 2px solid gray;
    background-color: white;
    transition: all 0.3s ease;
}
.radio-white-bg input[type="radio"]:checked + label {
    border-color: orange !important;
}
.radio-white-bg input[type="radio"]:checked + label::before {
    border-color: orange !important;
    background: radial-gradient(orange 0%, orange 40%, white 42%);
}
"""

def build_app():
    with gr.Blocks(css=custom_css) as demo:

        lang_selector = gr.Radio(
            choices=["中文", "English"],
            value="中文",
            label="介面語言",
            interactive=True,
            elem_classes="radio-white-bg"
        )

        header_md = gr.Markdown(value=HEADER_MD_ZH)
        text_input = gr.Textbox(label="輸入文字", placeholder=TEXTBOX_PLACEHOLDER_ZH, lines=10)
        footer_html = gr.HTML(value=FOOTER_ZH, visible=True)

        def switch_language(lang):
            if lang == "中文":
                return (
                    gr.update(label="介面語言"),
                    gr.update(value=HEADER_MD_ZH),
                    gr.update(placeholder=TEXTBOX_PLACEHOLDER_ZH, label="輸入文字"),
                    gr.update(value=FOOTER_ZH),
                )
            else:
                return (
                    gr.update(label="Interface Language"),
                    gr.update(value=HEADER_MD_EN),
                    gr.update(placeholder=TEXTBOX_PLACEHOLDER_EN, label="Input Text"),
                    gr.update(value=FOOTER_EN),
                )

        lang_selector.change(
            fn=switch_language,
            inputs=lang_selector,
            outputs=[lang_selector, header_md, text_input, footer_html],
        )

    return demo
