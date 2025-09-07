import subprocess
import pytesseract
from PIL import Image
import io
import time
import os


print("Seleccionar area de busqueda...")
region = subprocess.check_output(["slurp"]).decode("utf-8").strip()
print("Area seleccionada: {region}")


TARGETS = ["Saturnoisaturnita", "Bomba Svinina", "Noobini Pizzanini"]

while True:

    result = subprocess.run(["grim", "-g", region, "-"], stdout=subprocess.PIPE)


    img = Image.open(io.BytesIO(result.stdout))


    text = pytesseract.image_to_string(img)


    for target in TARGETS:
        if target.lower() in text.lower():
            print(f"⚠️ ¡Apareció {target}!")
            os.system('paplay /usr/share/sounds/freedesktop/stereo/complete.oga')

    time.sleep(1) 

