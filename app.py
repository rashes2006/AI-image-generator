from flask import Flask, request, render_template, send_file
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO

app = Flask(__name__)

client = genai.Client(api_key="AIzaSyDiaBNh1Hb6wo-gJLmA86Ykjog4CBKPvzk")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        prompt = request.form["prompt"]
        response = client.models.generate_content(
    model="gemini-2.0-flash-preview-image-generation",
    contents=prompt,
    config=types.GenerateContentConfig(
        response_modalities=["TEXT", "IMAGE"]   
    )
)


        for part in response.candidates[0].content.parts:
            if part.inline_data:
                img_data = part.inline_data.data
                return send_file(BytesIO(img_data), mimetype="image/png")
        return "No image returned."
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
