from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    moedaDe = "USD"
    moedaPara = "BRL"
    quantia = None
    resultado = None
    taxa = None
    historico = []

    if request.method == 'POST':
        moedaDe = request.form['moedaDe']
        moedaPara = request.form['moedaPara']
        quantia = float(request.form['quantia'])

        # Cotação atual
        url = f'https://economia.awesomeapi.com.br/json/last/{moedaDe}-{moedaPara}'
        response = requests.get(url)
        dados = response.json()
        chave = f'{moedaDe}{moedaPara}'
        taxa = float(dados[chave]['bid'])
        resultado = quantia * taxa

        # Histórico dos últimos 30 dias
        url_historico = f'https://economia.awesomeapi.com.br/json/daily/{moedaDe}-{moedaPara}/30'
        response_historico = requests.get(url_historico)
        dados_historico = response_historico.json()

        # Extrair datas e valores
        for item in reversed(dados_historico):  # inverter para ordem cronológica
            historico.append({
                'data': item['timestamp'],  # timestamp unix
                'valor': float(item['bid'])
            })

    return render_template('index.html', resultado=resultado, taxa=taxa, moedaDe=moedaDe, moedaPara=moedaPara, quantia=quantia, historico=historico)

if __name__ == '__main__':
    app.run(debug=True)
