from flask import Flask, render_template, request, url_for
import requests
import os

app = Flask(__name__)

# Load API key (make sure you set it in your environment variables)
API_KEY = os.getenv("SCREENSHOTBASE_API_KEY", "scr_live_9Qkn1gs01rivZqrFk7lusXPiqAUg85J86aU6bHvG")
SCREENSHOTBASE_BASE_ENDPOINT = "https://api.screenshotbase.com/v1/take"


@app.route('/', methods=['GET', 'POST'])
def home():
    screenshot_url = None

    if request.method == 'POST':
        target_url = request.form.get('url')
        format_ = request.form.get('format', 'png')
        full_page = request.form.get('full_page') == 'on'

        # Ensure the "static" directory exists
        os.makedirs('static', exist_ok=True)

        params = {
            "url": target_url,
            "format": format_,
            "full_page": int(full_page)
        }
        headers = {"apikey": API_KEY}

        try:
            # Request screenshot from ScreenshotBase API
            response = requests.get(
                SCREENSHOTBASE_BASE_ENDPOINT,
                params=params,
                headers=headers,
                timeout=30
            )
            response.raise_for_status()

            # Save image to /static
            image_extension = format_ if format_ != 'jpeg' else 'jpg'
            filename = f"screenshot.{image_extension}"
            image_path = os.path.join('static', filename)

            with open(image_path, 'wb') as f:
                f.write(response.content)

            # Use url_for to generate a proper static file URL
            screenshot_url = url_for('static', filename=filename)

        except requests.exceptions.RequestException as e:
            print(f"❌ Error capturing screenshot: {e}")

    return render_template('index.html', screenshot=screenshot_url)


if __name__ == '__main__':
    app.run(debug=True)
