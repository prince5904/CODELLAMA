import requests
import json
import gradio as gr

url = "http://localhost:11434/api/generate"

headers = {
    'Content-Type': 'application/json'
}

def generate_response(prompt, history):
    if history is None:
        history = []
    history.append(prompt)
    final_prompt = "\n".join(history)

    data = {
        "model": "codeguru",
        "prompt": final_prompt,
        "stream": False
    }

    response = requests.post(url, headers=headers, data=json.dumps(data))

    if response.status_code == 200:
        data = response.json()
        actual_response = data.get('response', '')
        return actual_response, history
    else:
        print("error:", response.text)
        return f"Error: {response.text}", history

interface = gr.Interface(
    fn=generate_response,
    inputs=[gr.Textbox(lines=4, placeholder="Enter your Prompt"), gr.State([])],
    outputs=["text", gr.State()]
)

interface.launch(share=True)
