from flask import Flask, render_template, url_for
import os

# Current directory
current_path = os.path.dirname(os.path.abspath(__file__))

# Initialize Flask
server = Flask(
    __name__,
    template_folder=current_path,
    static_folder=os.path.join(current_path, 'static')
)

# Route to home page
@server.route("/")
def home():
    # Path to images folder
    images_folder = os.path.join(server.static_folder, 'images')

    # Get list of all image filenames (png, jpg, jpeg, gif)
    image_files = [
        f for f in os.listdir(images_folder)
        if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif','.webp'))
    ]

    # Convert to URLs for HTML
    image_urls = [url_for('static', filename=f'images/{f}') for f in image_files]

    # Pass the URLs to the template
    return render_template("index.html", images=image_urls)

server.run(host="0.0.0.0",port=3000)