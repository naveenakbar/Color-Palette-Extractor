import os

from flask import Flask, render_template, request, url_for
from PIL import Image
import numpy as np
from sklearn.cluster import KMeans
from werkzeug.utils import secure_filename, redirect

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def get_colors(image_path, num_colors=10):
    #1. Open and Resize (Resize makes it faster)
    image = Image.open(image_path)
    image = image.convert('RGB')
    image = image.resize((200,200))
    image_array = np.array(image)

    #2. Reshape to a list of Pixels(RGB) , -1 tells it to calculate the length automatically
    pixels = image_array.reshape(-1, 3)

    #3.Use K_means to find clusters
    k_means = KMeans(n_clusters= num_colors, n_init=10)
    k_means.fit(pixels)

    #4.Get the Colors (center of clusters)
    colors = k_means.cluster_centers_.astype(int)

    #5.Convert RGB to Hex Strings for CSS
    hex_colors = [f"#{r:02x}{g:02x}{b:02x}" for r,g,b in colors]
    return hex_colors


@app.route("/", methods=['GET', 'POST'])
def index():
    if request.method == "POST":
        file = request.files['file']
        if file:
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            #Process the image directly from the upload
            colors = get_colors(filepath)
            image_file = filepath

            return render_template('index.html', colors=colors, image_file=image_file)

    return render_template('index.html', colors=None)

@app.route("/delete_image", methods=['POST'])
def delete_image():
    if request.method == "POST":
        filename = request.form.get('filepath')
        if filename:
            filename = os.path.basename(filename)
            filename_to_delete = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            if os.path.exists(filename_to_delete):
                os.remove(filename_to_delete)
                return redirect(url_for('index'))
    return redirect(url_for('index'))



if __name__ == "__main__":
    app.run(debug=True)