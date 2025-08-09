from flask import Flask, render_template, request, send_file
from rembg import remove
from PIL import Image
import io

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        mode = request.form.get("mode")  # auto or manual
        file = request.files.get("image")

        if not file or file.filename == "":
            return "No file selected!", 400

        input_image = Image.open(file.stream)

        if mode == "auto":
            # Automatic watermark/background removal
            output_image = remove(input_image)
        else:
            # Manual mode just returns the original image for now
            # You can later implement custom mask logic here
            output_image = input_image

        img_io = io.BytesIO()
        output_image.save(img_io, "PNG")
        img_io.seek(0)
        return send_file(img_io, mimetype="image/png", as_attachment=True, download_name="clearmark_result.png")

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
