from flask import Flask, render_template, request, redirect, url_for
from PIL import Image, ImageDraw, ImageFont
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')



@app.route('/editor', methods=['GET', 'POST'])
def editor():


    if request.method == 'POST':
        slika = request.files['slika']
        zgoraj = request.form['zgoraj']
        spodaj = request.form['spodaj']
        
        ime = secure_filename(slika.filename)
        if not ime:
            return 'Napaka: slika ni bila izbrana.'
        
        os.makedirs('uploads', exist_ok=True)
        pot = os.path.join('uploads', ime)
        slika.save(pot)

        img = Image.open(pot).convert('RGB')
        draw = ImageDraw.Draw(img)
        velikost = 35

        try:
            font = ImageFont.truetype(
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", velikost
            )
        except OSError:
            font = ImageFont.load_default(size=velikost)

  
        zgoraj_okvir = draw.textbbox(
            (0, 0), zgoraj, font=font, stroke_width=2
        )
        zgoraj_sirina = zgoraj_okvir[2] - zgoraj_okvir[0]
        zgoraj_x = (img.width - zgoraj_sirina) / 2
        draw.text(
            (zgoraj_x, 20),
            zgoraj,
            font=font,
            fill='white',
            stroke_width=2,
            stroke_fill='black'
        )


        spodaj_okvir = draw.textbbox(
            (0, 0), spodaj, font=font, stroke_width=2
        )
        spodaj_sirina = spodaj_okvir[2] - spodaj_okvir[0]
        spodaj_visina = spodaj_okvir[3] - spodaj_okvir[1]
        spodaj_x = (img.width - spodaj_sirina) / 2
        spodaj_y = img.height - spodaj_visina - 30
        draw.text(
            (spodaj_x, spodaj_y),
            spodaj,
            font=font,
            fill='white',
            stroke_width=2,
            stroke_fill='black'
        )

        os.makedirs('static/generated', exist_ok=True)
        img.save(os.path.join('static/generated', ime))
        return redirect(url_for('rezultat', slika=ime))
    return render_template('editor.html')



@app.route('/rezultat')
def rezultat():
    slika = request.args.get('slika')
    if not slika:
        return redirect(url_for('editor'))
    return render_template('result.html', slika=slika)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
