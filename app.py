import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
from flask import Flask, render_template, request, jsonify
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

# 1. Değişkenleri Tanımlama (Fuzzification)
sicaklik = ctrl.Antecedent(np.arange(0, 51, 1), 'sicaklik')
nem = ctrl.Antecedent(np.arange(0, 101, 1), 'nem')
ruzgar = ctrl.Antecedent(np.arange(0, 101, 1), 'ruzgar')
kuruluk = ctrl.Antecedent(np.arange(0, 101, 1), 'kuruluk')
radyasyon = ctrl.Antecedent(np.arange(0, 1001, 1), 'radyasyon')
insan_faktoru = ctrl.Antecedent(np.arange(0, 11, 1), 'insan_faktoru')

yangin_riski = ctrl.Consequent(np.arange(0, 101, 1), 'yangin_riski')

# 2. Üyelik Fonksiyonları
sicaklik['dusuk'] = fuzz.trimf(sicaklik.universe, [0, 0, 20])
sicaklik['normal'] = fuzz.trimf(sicaklik.universe, [15, 25, 35])
sicaklik['yuksek'] = fuzz.trimf(sicaklik.universe, [30, 50, 50])

nem['dusuk'] = fuzz.trimf(nem.universe, [0, 0, 40])
nem['normal'] = fuzz.trimf(nem.universe, [30, 50, 70])
nem['yuksek'] = fuzz.trimf(nem.universe, [60, 100, 100])

ruzgar['hafif'] = fuzz.trimf(ruzgar.universe, [0, 0, 30])
ruzgar['orta'] = fuzz.trimf(ruzgar.universe, [20, 50, 80])
ruzgar['siddetli'] = fuzz.trimf(ruzgar.universe, [60, 100, 100])

kuruluk['dusuk'] = fuzz.trimf(kuruluk.universe, [0, 0, 40])
kuruluk['orta'] = fuzz.trimf(kuruluk.universe, [30, 50, 70])
kuruluk['yuksek'] = fuzz.trimf(kuruluk.universe, [60, 100, 100])

radyasyon['zayif'] = fuzz.trimf(radyasyon.universe, [0, 0, 400])
radyasyon['orta'] = fuzz.trimf(radyasyon.universe, [300, 500, 700])
radyasyon['guclu'] = fuzz.trimf(radyasyon.universe, [600, 1000, 1000])

insan_faktoru['dusuk'] = fuzz.trimf(insan_faktoru.universe, [0, 0, 4])
insan_faktoru['orta'] = fuzz.trimf(insan_faktoru.universe, [3, 5, 7])
insan_faktoru['yuksek'] = fuzz.trimf(insan_faktoru.universe, [6, 10, 10])

yangin_riski['cok_dusuk'] = fuzz.trimf(yangin_riski.universe, [0, 0, 25])
yangin_riski['dusuk'] = fuzz.trimf(yangin_riski.universe, [15, 30, 45])
yangin_riski['orta'] = fuzz.trimf(yangin_riski.universe, [35, 50, 65])
yangin_riski['yuksek'] = fuzz.trimf(yangin_riski.universe, [55, 75, 90])
yangin_riski['kritik'] = fuzz.trimf(yangin_riski.universe, [80, 100, 100])

# 3. Kural Tabanı (16 kural)
kurallar = [
    ctrl.Rule(sicaklik['yuksek'] & nem['dusuk'] & ruzgar['siddetli'], yangin_riski['kritik'], label='Kural 1'),
    ctrl.Rule(sicaklik['yuksek'] & kuruluk['yuksek'] & insan_faktoru['yuksek'], yangin_riski['kritik'], label='Kural 2'),
    ctrl.Rule(sicaklik['normal'] & nem['normal'] & ruzgar['hafif'], yangin_riski['dusuk'], label='Kural 3'),
    ctrl.Rule(sicaklik['dusuk'] & nem['yuksek'] & kuruluk['dusuk'], yangin_riski['cok_dusuk'], label='Kural 4'),
    ctrl.Rule(ruzgar['siddetli'] & kuruluk['yuksek'] & radyasyon['guclu'], yangin_riski['kritik'], label='Kural 5'),
    ctrl.Rule(sicaklik['normal'] & nem['dusuk'] & insan_faktoru['orta'], yangin_riski['orta'], label='Kural 6'),
    ctrl.Rule(sicaklik['dusuk'] & radyasyon['zayif'] & ruzgar['hafif'], yangin_riski['cok_dusuk'], label='Kural 7'),
    ctrl.Rule(kuruluk['orta'] & nem['normal'] & sicaklik['yuksek'], yangin_riski['yuksek'], label='Kural 8'),
    ctrl.Rule(insan_faktoru['yuksek'] & ruzgar['orta'] & nem['dusuk'], yangin_riski['yuksek'], label='Kural 9'),
    ctrl.Rule(sicaklik['normal'] & radyasyon['orta'] & kuruluk['orta'], yangin_riski['orta'], label='Kural 10'),
    ctrl.Rule(nem['yuksek'] & ruzgar['siddetli'] & sicaklik['dusuk'], yangin_riski['dusuk'], label='Kural 11'),
    ctrl.Rule(radyasyon['guclu'] & insan_faktoru['orta'] & sicaklik['yuksek'], yangin_riski['yuksek'], label='Kural 12'),
    ctrl.Rule(kuruluk['dusuk'] & insan_faktoru['dusuk'] & nem['normal'], yangin_riski['cok_dusuk'], label='Kural 13'),
    ctrl.Rule(ruzgar['orta'] & sicaklik['normal'] & kuruluk['yuksek'], yangin_riski['orta'], label='Kural 14'),
    ctrl.Rule(sicaklik['yuksek'] & nem['dusuk'] & ruzgar['hafif'], yangin_riski['yuksek'], label='Kural 15'),
    ctrl.Rule(insan_faktoru['yuksek'] & radyasyon['guclu'] & kuruluk['orta'], yangin_riski['yuksek'], label='Kural 16'),
]

# 4. Kontrol Sistemi
risk_ctrl = ctrl.ControlSystem(kurallar)
risk_sim = ctrl.ControlSystemSimulation(risk_ctrl)

def plot_to_base64(fig):
    img = io.BytesIO()
    fig.savefig(img, format='png', bbox_inches='tight', transparent=True)
    img.seek(0)
    plot_url = base64.b64encode(img.getvalue()).decode()
    plt.close(fig)
    return f"data:image/png;base64,{plot_url}"

def render_membership(var, title):
    plt.close('all')
    var.view()
    fig = plt.gcf()
    fig.set_size_inches(5, 3)
    ax = fig.gca()
    ax.set_title(title, color="white")
    ax.tick_params(colors='white')
    for spine in ax.spines.values():
        spine.set_edgecolor('white')
    
    # Text and Legend color updates
    for text in ax.texts:
        text.set_color('white')
    legend = ax.get_legend()
    if legend:
        for text in legend.get_texts():
            text.set_color('white')
        legend.get_frame().set_facecolor('#0f111a')
        legend.get_frame().set_edgecolor('white')
        
    return plot_to_base64(fig)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_membership_graphs', methods=['GET'])
def get_membership_graphs():
    graphs = {
        'sicaklik': render_membership(sicaklik, "Sıcaklık Üyelik Fonksiyonu"),
        'nem': render_membership(nem, "Nem Oranı Üyelik Fonksiyonu"),
        'ruzgar': render_membership(ruzgar, "Rüzgar Hızı Üyelik Fonksiyonu"),
        'kuruluk': render_membership(kuruluk, "Kuruluk Oranı Üyelik Fonksiyonu"),
        'radyasyon': render_membership(radyasyon, "Güneş Radyasyonu Üyelik Fonksiyonu"),
        'insan_faktoru': render_membership(insan_faktoru, "İnsan Faktörü Üyelik Fonksiyonu"),
        'yangin_riski': render_membership(yangin_riski, "Yangın Riski Çıkış Fonksiyonu")
    }
    return jsonify(graphs)

@app.route('/get_all_rules', methods=['GET'])
def get_all_rules():
    tum_kurallar = []
    for r in risk_sim.ctrl.rules:
        kural_metni = str(r).split('\n')[0].replace('IF ', '').replace(' THEN', ' =>')
        tum_kurallar.append(kural_metni)
    return jsonify(tum_kurallar)

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.json
    
    try:
        risk_sim.input['sicaklik'] = float(data['sicaklik'])
        risk_sim.input['nem'] = float(data['nem'])
        risk_sim.input['ruzgar'] = float(data['ruzgar'])
        risk_sim.input['kuruluk'] = float(data['kuruluk'])
        risk_sim.input['radyasyon'] = float(data['radyasyon'])
        risk_sim.input['insan_faktoru'] = float(data['insan_faktoru'])
        
        # Durulaştırma centroid ile otomatik yapılıyor
        risk_sim.compute()
        
        sonuc = risk_sim.output['yangin_riski']
        
        # Aktif Kuralları Bul
        aktif_kurallar = []
        for r in risk_sim.ctrl.rules:
            firing_strength = r.aggregate_firing[risk_sim]
            if firing_strength > 0:
                aktif_kurallar.append({
                    'kural': str(r).split('\n')[0].replace('IF ', '').replace(' THEN', ' =>'),
                    'aktivasyon': round(float(firing_strength), 3)
                })
        
        aktif_kurallar = sorted(aktif_kurallar, key=lambda x: x['aktivasyon'], reverse=True)

        # Çıktı Grafiği Oluşturma
        plt.close('all')
        yangin_riski.view(sim=risk_sim)
        fig = plt.gcf()
        fig.set_size_inches(8, 4)
        ax = fig.gca()
        ax.set_title(f"Yangın Riski Bulanık Çıktısı: {round(sonuc, 2)}", color="white")
        ax.tick_params(colors='white')
        for spine in ax.spines.values():
            spine.set_edgecolor('white')
            
        # Text and Legend color updates
        for text in ax.texts:
            text.set_color('white')
        legend = ax.get_legend()
        if legend:
            for text in legend.get_texts():
                text.set_color('white')
            legend.get_frame().set_facecolor('#0f111a')
            legend.get_frame().set_edgecolor('white')
            
        graph_url = plot_to_base64(fig)
        
        return jsonify({
            'success': True,
            'score': round(sonuc, 2),
            'graph': graph_url,
            'active_rules': aktif_kurallar
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
