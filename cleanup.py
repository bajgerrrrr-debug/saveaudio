import os, time

FOLDER = "downloads"
MAX_AGE = 3600  # 1 hodina

while True:
    now = time.time()
    for f in os.listdir(FOLDER):
        path = os.path.join(FOLDER, f)
        if os.path.isfile(path) and now - os.path.getmtime(path) > MAX_AGE:
            os.remove(path)
    time.sleep(600)
