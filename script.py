import os
import requests

# Set the zoom levels you want
zoom_levels = range(0, 7)  # z = 0..4
output_folder = "tiles"

for z in zoom_levels:
    for x in range(2**z):
        for y in range(2**z):
            url = f"http://tiles.cdnst.net/base/{z}/{x}/{y}.png"
            folder = os.path.join(output_folder, str(z), str(x))
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, f"{y}.png")

            try:
                r = requests.get(url, timeout=5)
                if r.status_code == 200:
                    with open(path, "wb") as f:
                        f.write(r.content)
                    print(f"Downloaded {z}/{x}/{y}")
                else:
                    print(f"Tile not found: {z}/{x}/{y}")
            except Exception as e:
                print(f"Error {z}/{x}/{y}: {e}")
