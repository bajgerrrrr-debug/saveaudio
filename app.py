from flask import Flask, render_template, request, jsonify, send_from_directory
import yt_dlp, os, uuid, threading

app = Flask(__name__)
DOWNLOADS = "downloads"
progress = {}

os.makedirs(DOWNLOADS, exist_ok=True)

def hook(d):
    if d['status'] == 'downloading':
        progress[d['filename']] = d.get('_percent_str', '0%')

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/download", methods=["POST"])
def download():
    data = request.json
    url = data["url"]
    fmt = data["format"]
    uid = str(uuid.uuid4())

    filename = f"{uid}.%(ext)s"

    ydl_opts = {
        "outtmpl": f"{DOWNLOADS}/{filename}",
        "progress_hooks": [hook],
        "quiet": True
    }

    if fmt == "audio":
        ydl_opts.update({
            "format": "bestaudio",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3"
            }]
        })

    def run():
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.extract_info(url, download=True)

    threading.Thread(target=run).start()
    return jsonify({"id": uid})

@app.route("/progress/<uid>")
def get_progress(uid):
    for k, v in progress.items():
        if uid in k:
            return jsonify({"progress": v})
    return jsonify({"progress": "0%"})
