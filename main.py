import numpy as np
from flask import Flask, render_template, request
from PIL import Image
from sklearn.cluster import KMeans

app = Flask(__name__)

def get_dominant_colors(image, k=5):
    image = image.resize((200, 200))

    img_array = np.array(image)

    img_array = img_array.reshape((img_array.shape[0] * img_array.shape[1], 3))

    clt = KMeans(n_clusters=k)
    clt.fit(img_array)

    dominant_colors = clt.cluster_centers_

    hex_colors = []
    for color in dominant_colors:
        r, g, b = int(color[0]), int(color[1]), int(color[2])
        hex_code = f"#{r:02x}{g:02x}{b:02x}"
        hex_colors.append(hex_code)

    return hex_colors

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        if 'file' not in request.files:
            return render_template("index.html")
        
        file = request.files['file']

        if file.filename == '':
            return render_template("index.html")

        if file:
            img = Image.open(file)
            
            img = img.convert('RGB')
            
            colors = get_dominant_colors(img)
            
            return render_template("index.html", colors=colors, image_uploaded=True)

    return render_template("index.html", image_uploaded=False)

if __name__ == "__main__":
    app.run(debug=True)