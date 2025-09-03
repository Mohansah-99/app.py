from flask import Flask, request, jsonify
import requests
import re

app = Flask(__name__)

# Function to extract Instagram video URL
def get_instagram_video(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }
        response = requests.get(url, headers=headers)
        
        # Extract video URL using regex (Instagram embeds video in <meta property="og:video">)
        video_url = re.search(r'<meta property="og:video" content="(.*?)"', response.text)
        image_url = re.search(r'<meta property="og:image" content="(.*?)"', response.text)

        if video_url:
            return {"type": "video", "url": video_url.group(1)}
        elif image_url:
            return {"type": "image", "url": image_url.group(1)}
        else:
            return None
    except Exception as e:
        return None

@app.route('/download', methods=['POST'])
def download():
    data = request.get_json()
    insta_url = data.get("url")

    if not insta_url:
        return jsonify({"error": "No URL provided"}), 400

    media = get_instagram_video(insta_url)

    if media:
        return jsonify({"status": "success", "media": media})
    else:
        return jsonify({"status": "error", "message": "Could not extract media"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
