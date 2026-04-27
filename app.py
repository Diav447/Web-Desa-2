import json
from flask import Flask, render_template
from flask import request, redirect, url_for

app = Flask(__name__)

def get_data():
    with open('database.json', 'r') as f:
        return json.load(f)

@app.route('/')
def index():
    data = get_data()
    return render_template('index.html', 
                           desa=data['info_desa'], 
                           berita=data['berita'], 
                           perangkat=data.get('perangkat', []), # Tambahin ini
                           desa_data=data)

@app.route('/berita/<int:id>')
def detail_berita(id):
    data = get_data()
    # Cari berita yang ID-nya cocok
    berita_item = next((b for b in data['berita'] if b['id'] == id), None)
    if berita_item:
        return render_template('detail.html', berita=berita_item, desa=data['info_desa'])
    return "Berita Tidak Ditemukan", 404

# Halaman Admin buat liat daftar berita
@app.route('/admin')
def admin():
    data = get_data()
    return render_template('admin.html', berita=data['berita'])

# Proses tambah berita baru
@app.route('/admin/tambah', methods=['POST'])
def tambah_berita():
    data = get_data()
    new_id = len(data['berita']) + 1
    new_post = {
        "id": new_id,
        "judul": request.form.get('judul'),
        "isi": request.form.get('isi'),
        "tanggal": request.form.get('tanggal')
    }
    data['berita'].append(new_post)
    
    with open('database.json', 'w') as f:
        json.dump(data, f, indent=4)
        
    return redirect(url_for('admin'))

@app.route('/admin/hapus/<int:id>')
def hapus_berita(id):
    data = get_data()
    # Filter berita, buang yang ID-nya cocok
    data['berita'] = [b for b in data['berita'] if b['id'] != id]
    
    with open('database.json', 'w') as f:
        json.dump(data, f, indent=4)
        
    return redirect(url_for('admin'))

@app.route('/aspirasi/kirim', methods=['POST'])
def kirim_aspirasi():
    data = get_data()
    aspirasi_baru = {
        "nama": request.form.get('nama'),
        "pesan": request.form.get('pesan'),
        "tanggal": "2026-04-27" # Hardcode aja biar cepet wkwk
    }
    data['aspirasi'].append(aspirasi_baru)
    
    with open('database.json', 'w') as f:
        json.dump(data, f, indent=4)
        
    return redirect(url_for('index')) # Balik ke depan lagi

if __name__ == '__main__':
   app.run(debug=True, port=8080)
