from typing import Callable
import gradio as gr
import base64

from fish_speech.i18n import i18n
from tools.inference_engine.utils import normalize_text
from tools.webui.variables import (
    HEADER_MD_ZH,
    HEADER_MD_EN,
    TEXTBOX_PLACEHOLDER_ZH,
    TEXTBOX_PLACEHOLDER_EN,
)

def img_to_base64_str(img_path):
    with open(img_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

csie_logo_b64 = img_to_base64_str("CSIE logo.png")
fuda_logo_b64 = img_to_base64_str("輔大資工.png")

FOOTER_ZH = f"""
<div style="padding:10px 0; border-top:1px solid #ccc; font-size:14px; color:#333; font-weight:600; text-align:left;">
    <div style="margin-bottom:10px;">
        <div>系統開發：李偉源 / 徐嘉連</div>
        <div>電子郵件：alien@csie.fju.edu.tw</div>
    </div>
    <div style="display:flex; align-items:center; gap:15px; margin-bottom:10px;">
        <a href="https://alienatfju.github.io/lab/" target="_blank" rel="noopener noreferrer">
            <img src="data:image/png;base64,{csie_logo_b64}" alt="CSIE Logo" style="max-height:80px; height:auto;"/>
        </a>
        <div style="font-size:18px; font-weight:bold;">
            <a href="https://alienatfju.github.io/lab/" target="_blank" rel="noopener noreferrer" style="color:#333; text-decoration:none;">
                知識工程實驗室 / Knowledge Engineering Lab
            </a>
        </div>
    </div>

    <h3>致謝</h3>
    <p>特別感謝錦繡台灣語言協會（Formosa Languages Association）提供寶貴的泰雅語語音資料，使本系統得以順利開發。</p>

    <div style="margin-top:15px;">
        <a href="https://csie2.fju.edu.tw/" target="_blank" rel="noopener noreferrer">
            <img src="data:image/png;base64,{fuda_logo_b64}" alt="輔大資工" style="max-height:80px; height:auto;"/>
        </a>
    </div>
</div>
"""

FOOTER_EN = f"""
<div style="padding:10px 0; border-top:1px solid #ccc; font-size:14px; color:#333; font-weight:600; text-align:left;">
    <div style="margin-bottom:10px;">
        <div>System Design: Wei-Yuan Li / Jia-Lien Hsu</div>
        <div>Email: alien@csie.fju.edu.tw</div>
    </div>
    <div style="display:flex; align-items:center; gap:15px; margin-bottom:10px;">
        <a href="https://alienatfju.github.io/lab/" target="_blank" rel="noopener noreferrer">
            <img src="data:image/png;base64,{csie_logo_b64}" alt="CSIE Logo" style="max-height:60px; height:auto;"/>
        </a>
        <div style="font-size:18px; font-weight:bold;">
            <a href="https://alienatfju.github.io/lab/" target="_blank" rel="noopener noreferrer" style="color:#333; text-decoration:none;">
                Knowledge Engineering Lab
            </a>
        </div>
    </div>

    <h3>Acknowledgements</h3>
    <p>Special thanks to the Formosa Languages Association for providing valuable Atayal speech data, which enabled the successful development of this system.</p>

    <div style="margin-top:15px;">
        <a href="https://csie2.fju.edu.tw/" target="_blank" rel="noopener noreferrer">
            <img src="data:image/png;base64,{fuda_logo_b64}" alt="Fu Jen CSIE" style="max-height:80px; height:auto;"/>
        </a>
    </div>
</div>
"""

custom_css = """
#lang_selector .gr-form { 
    flex-direction: row; 
    flex-wrap: wrap; 
    gap: 0.5rem; 
    font-family: 'Segoe UI';  /* 中文預設字體 */
}
#lang_selector .gr-form > div { 
    display: contents; 
}
#lang_selector input[type="radio"] {
    display: none;
}
#lang_selector label {
    border: 1.5px solid #eee;
    border-radius: 6px;
    padding: 0.4rem 1rem 0.4rem 1.8rem;
    background-color: white;
    color: black;
    position: relative;
    cursor: pointer;
    font-weight: 300;
    display: inline-block;
    margin-right: 2px;
    font-family: inherit;  /* 繼承父層字體，預設是Segoe UI */
}
#lang_selector label::before {
    content: "";
    position: absolute;
    left: 0.8rem;
    top: 50%;
    transform: translateY(-50%);
    height: 14px;
    width: 14px;
    border-radius: 50%;
    border: 2px solid #eee;
    background: white;
    box-sizing: border-box;
}
#lang_selector label:has(input[type="radio"]:checked)::before {
    border-color: #F97316;
    background:
        radial-gradient(circle, white 25%, transparent 51%),
        conic-gradient(#F97316 0% 100%);
}

/* 第二個語言選項(英文)字體改為 Source Sans Pro，字重 400 */
#lang_selector .gr-form > div:nth-child(2) label {
    font-family: 'Source Sans Pro', sans-serif;
    font-weight: 400;
}"""

def build_app(inference_fct: Callable, theme: str = "light") -> gr.Blocks:
    with gr.Blocks(css=custom_css, theme=gr.themes.Base()) as app:

        lang_selector = gr.Radio(
            label="介面語言",
            choices=["中文", "English"],
            value="中文",
            interactive=True,
            elem_id="lang_selector"
        )

        # 中文區塊
        with gr.Column(visible=True, elem_id="zh_ui") as zh_ui:
            gr.Markdown(HEADER_MD_ZH)

            with gr.Row():
                text_zh = gr.Textbox(
                    label="輸入文字",
                    placeholder=TEXTBOX_PLACEHOLDER_ZH,
                    lines=10,
                )
                with gr.Column(scale=0.5, min_width=200):  # type: ignore
                    audio_zh = gr.Audio(
                        label="產生音訊",
                        type="numpy",
                        interactive=False,
                    )
                    generate_zh = gr.Button(value="🎧 語音生成", variant="primary")
                    clear_zh = gr.Button(value="清除", variant="secondary")  # 新增清除按鈕

            refined_text_zh = gr.Textbox(
                label="即時轉換文字",
                placeholder="正規化結果預覽 (目前只支援中文)",
                lines=5,
                interactive=False,
                visible=False,
            )
            normalize_zh = gr.Checkbox(label="文字正規化", value=False, visible=False)

            with gr.Tab(label="進階設定", visible=False):
                chunk_length_zh = gr.Slider(0, 300, value=200, step=8, label="迭代提示長度，0表示關閉")
                max_new_tokens_zh = gr.Slider(0, 2048, value=0, step=8, label="每批最大token數，0表示無限制")
                with gr.Row():
                    top_p_zh = gr.Slider(0.6, 0.9, value=0.7, step=0.01, label="Top-P")
                    repetition_penalty_zh = gr.Slider(1, 1.5, value=1.2, step=0.01, label="重複懲罰")
                with gr.Row():
                    temperature_zh = gr.Slider(0.6, 0.9, value=0.7, step=0.01, label="溫度")
                    seed_zh = gr.Number(value=0, label="種子", info="種子為0時隨機推論，其他值為固定推論")

            with gr.Tab(label="參考音訊", visible=False):
                gr.Markdown("5到10秒的參考音訊，有助於指定說話者。")
                reference_id_zh = gr.Textbox(label="參考ID", placeholder="留空時使用上傳的參考音訊")
                use_memory_cache_zh = gr.Radio(label="使用記憶快取", choices=["on", "off"], value="on")
                reference_audio_zh = gr.Audio(label="參考音訊", type="filepath")
                reference_text_zh = gr.Textbox(label="參考文字", lines=1, placeholder="在一无所知中，梦里的一天结束了，一个新的「轮回」便会开始。")

            error_zh = gr.HTML(label="錯誤訊息")

        # 英文區塊
        with gr.Column(visible=False, elem_id="en_ui") as en_ui:
            gr.Markdown(HEADER_MD_EN)

            with gr.Row():
                text_en = gr.Textbox(
                    label="Input Text",
                    placeholder=TEXTBOX_PLACEHOLDER_EN,
                    lines=10,
                )
                with gr.Column(scale=0.5, min_width=200):  # type: ignore
                    audio_en = gr.Audio(
                        label="Generated Audio",
                        type="numpy",
                        interactive=False,
                    )
                    generate_en = gr.Button(value="🎧 Generate", variant="primary")
                    clear_en = gr.Button(value="Clear", variant="secondary")  # 新增清除按鈕

            refined_text_en = gr.Textbox(
                label="Realtime Transform Text",
                placeholder="Normalization Result Preview (Currently Only Chinese)",
                lines=5,
                interactive=False,
                visible=False,
            )
            normalize_en = gr.Checkbox(label="Text Normalization", value=False, visible=False)

            with gr.Tab(label="Advanced Config", visible=False):
                chunk_length_en = gr.Slider(0, 300, value=200, step=8, label="Iterative Prompt Length, 0 means off")
                max_new_tokens_en = gr.Slider(0, 2048, value=0, step=8, label="Maximum tokens per batch, 0 means no limit")
                with gr.Row():
                    top_p_en = gr.Slider(0.6, 0.9, value=0.7, step=0.01, label="Top-P")
                    repetition_penalty_en = gr.Slider(1, 1.5, value=1.2, step=0.01, label="Repetition Penalty")
                with gr.Row():
                    temperature_en = gr.Slider(0.6, 0.9, value=0.7, step=0.01, label="Temperature")
                    seed_en = gr.Number(value=0, label="Seed", info="0 means randomized inference, otherwise deterministic")

            with gr.Tab(label="Reference Audio", visible=False):
                gr.Markdown("5 to 10 seconds of reference audio, useful for specifying speaker.")
                reference_id_en = gr.Textbox(label="Reference ID", placeholder="Leave empty to use uploaded references")
                use_memory_cache_en = gr.Radio(label="Use Memory Cache", choices=["on", "off"], value="on")
                reference_audio_en = gr.Audio(label="Reference Audio", type="filepath")
                reference_text_en = gr.Textbox(label="Reference Text", lines=1, placeholder="In a world of ignorance, a day in a dream ends, a new 'cycle' begins.")

            error_en = gr.HTML(label="Error Message")

        footer = gr.HTML(FOOTER_ZH, elem_id="footer_html")

        # 語言切換事件
        def switch_language(lang):
            if lang == "中文":
                return (
                    gr.update(visible=True),
                    gr.update(visible=False),
                    gr.update(value=FOOTER_ZH),
                    gr.update(label="介面語言"),
                )
            else:
                return (
                    gr.update(visible=False),
                    gr.update(visible=True),
                    gr.update(value=FOOTER_EN),
                    gr.update(label="Interface Language"),
                )

        lang_selector.change(
            switch_language,
            inputs=lang_selector,
            outputs=[zh_ui, en_ui, footer, lang_selector],
        )

        # 中文事件綁定
        text_zh.input(fn=normalize_text, inputs=[text_zh, normalize_zh], outputs=[refined_text_zh])
        generate_zh.click(
            inference_fct,
            [
                refined_text_zh,
                normalize_zh,
                reference_id_zh,
                reference_audio_zh,
                reference_text_zh,
                max_new_tokens_zh,
                chunk_length_zh,
                top_p_zh,
                repetition_penalty_zh,
                temperature_zh,
                seed_zh,
                use_memory_cache_zh,
            ],
            [audio_zh, error_zh],
            concurrency_limit=1,
        )

        # 新增中文清除按鈕事件
        def clear_zh_text():
            return "", ""
        clear_zh.click(fn=clear_zh_text, inputs=None, outputs=[text_zh, refined_text_zh])

        # 英文事件綁定
        text_en.input(fn=normalize_text, inputs=[text_en, normalize_en], outputs=[refined_text_en])
        generate_en.click(
            inference_fct,
            [
                refined_text_en,
                normalize_en,
                reference_id_en,
                reference_audio_en,
                reference_text_en,
                max_new_tokens_en,
                chunk_length_en,
                top_p_en,
                repetition_penalty_en,
                temperature_en,
                seed_en,
                use_memory_cache_en,
            ],
            [audio_en, error_en],
            concurrency_limit=1,
        )

        # 新增英文清除按鈕事件
        def clear_en_text():
            return "", ""
        clear_en.click(fn=clear_en_text, inputs=None, outputs=[text_en, refined_text_en])

    return app
