from flask import Flask, request

app = Flask(__name__)

data_topup = []


@app.route('/', methods=['GET', 'POST'])
def form_topup():
    if request.method == 'POST':
        game_name = request.form.get('gameName')
        game_id = request.form.get('gameId')
        zone_id = request.form.get('zoneId')
        email = request.form.get('email')
        payment = request.form.get('payment')
        nominal = request.form.get('nominal')

        data_topup.append({
            'Game': game_name,
            'Game ID': game_id,
            'Zone ID': zone_id,
            'Email': email,
            'Payment': payment,
            'Nominal': nominal
        })

        result_html = """
        <html>
        <head>
            <title>Hasil Top Up</title>
            <style>
                body {
                    background: linear-gradient(135deg, #0b0b0b, #2a0e0e);
                    color: #fff;
                    font-family: "Poppins", sans-serif;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    min-height: 100vh;
                    margin: 0;
                }
                table {
                    border-collapse: collapse;
                    width: 80%;
                    background-color: rgba(25, 25, 25, 0.95);
                    border-radius: 12px;
                    overflow: hidden;
                    box-shadow: 0 0 15px rgba(120, 0, 0, 0.3);
                }
                th, td {
                    border: 1px solid #3a0f0f;
                    padding: 12px 16px;
                    text-align: left;
                }
                th {
                    background-color: #661d1d;
                }
                tr:nth-child(even) {
                    background-color: rgba(50, 20, 20, 0.5);
                }
                a {
                    display: inline-block;
                    margin-top: 20px;
                    text-decoration: none;
                    background-color: #661d1d;
                    color: #fff;
                    padding: 10px 18px;
                    border-radius: 6px;
                    transition: 0.3s;
                }
                a:hover {
                    background-color: #852020;
                    transform: scale(1.05);
                }
                h2 {
                    text-align: center;
                    color: #b33a3a;
                }
                .container {
                    text-align: center;
                }
            </style>
        </head>
        <body>
        <div class="container">
            <h2>Data Top Up Anda</h2>
            <table>
                <tr><th>Game</th><th>Game ID</th><th>Zone ID</th><th>Email</th><th>Metode Pembayaran</th><th>Nominal</th></tr>
        """
        for d in data_topup:
            result_html += f"<tr><td>{d['Game']}</td><td>{d['Game ID']}</td><td>{d['Zone ID']}</td><td>{d['Email']}</td><td>{d['Payment']}</td><td>{d['Nominal']}</td></tr>"
        result_html += "</table><br><a href='/'>Kembali</a></div></body></html>"
        return result_html

    return """
    <html>
    <head>
      <title>Form Top Up Game ID</title>
      <style>
        body {
          background: linear-gradient(135deg, #0a0a0a, #2c0f0f);
          color: #fff;
          font-family: "Poppins", sans-serif;
          display: flex;
          justify-content: center;
          align-items: center;
          height: 100vh;
          margin: 0;
        }

        .form-container {
          background-color: rgba(25, 25, 25, 0.95);
          padding: 40px 50px;
          border-radius: 16px;
          width: 480px;
          box-shadow: inset 0 0 10px rgba(100, 0, 0, 0.4), 0 0 15px rgba(100, 0, 0, 0.4);
          border: 2px solid #661d1d;
        }

        h2 {
          margin-bottom: 25px;
          font-size: 24px;
          font-weight: 700;
          color: #b33a3a;
          text-align: center;
        }

        label {
          display: block;
          font-size: 15px;
          margin-bottom: 8px;
        }

        input, select {
          width: 100%;
          padding: 14px;
          border-radius: 10px;
          border: 2px solid #661d1d;
          background-color: #1b1b1b;
          color: #fff;
          font-size: 14px;
          margin-bottom: 18px;
          transition: all 0.3s ease;
        }

        input:focus, select:focus {
          border-color: #b33a3a;
          box-shadow: 0 0 8px #b33a3a;
          outline: none;
        }

        input::placeholder { color: #aaa; }

        .row { display: flex; gap: 15px; }
        .row div { flex: 1; }

        hr {
          border: none;
          height: 2px;
          background-color: #661d1d;
          margin: 25px 0;
          box-shadow: 0 0 5px rgba(179, 58, 58, 0.6);
        }

        .info {
          font-weight: 600;
          margin-bottom: 20px;
          color: #c77b7b;
          text-align: center;
        }

        button {
          width: 100%;
          padding: 14px;
          border: 2px solid #661d1d;
          border-radius: 10px;
          background-color: #661d1d;
          color: #fff;
          font-size: 16px;
          font-weight: 600;
          cursor: pointer;
          transition: 0.3s;
        }

        button:hover {
          background-color: #8b2222;
          border-color: #b33a3a;
          box-shadow: 0 0 10px rgba(179, 58, 58, 0.6);
          transform: scale(1.05);
        }
      </style>
    </head>
    <body>
      <div class="form-container">
        <h2>Dunia Games</h2>
        <form method="POST">

          <label for="gameName">Pilih Game</label>
          <select id="gameName" name="gameName" required>
            <option value="">-- Pilih Game --</option>
            <option value="Mobile Legends">Mobile Legends</option>
            <option value="Free Fire">Free Fire</option>
            <option value="Genshin Impact">Genshin Impact</option>
            <option value="PUBG Mobile">PUBG Mobile</option>
            <option value="Honkai Star Rail">Honkai Star Rail</option>
          </select>

          <div class="row">
            <div>
              <label for="gameId">Game ID</label>
              <input type="text" id="gameId" name="gameId" placeholder="Ex. 123456789" required>
            </div>
            <div>
              <label for="zoneId">Zone ID</label>
              <input type="text" id="zoneId" name="zoneId" placeholder="Ex. 12345" required>
            </div>
          </div>

          <label for="email">Email</label>
          <input type="email" id="email" name="email" placeholder="Ex. email@test.com" required>

          <label for="payment">Metode Pembayaran</label>
          <select id="payment" name="payment" required>
            <option value="">-- Pilih Pembayaran --</option>
            <option value="DANA">DANA</option>
            <option value="GoPay">GoPay</option>
            <option value="OVO">OVO</option>
            <option value="Pulsa Telkomsel">Pulsa Telkomsel</option>
            <option value="Transfer Bank">Transfer Bank</option>
            <option value="QRIS">QRIS</option>
          </select>

          <label for="nominal">Nominal Top Up</label>
          <select id="nominal" name="nominal" required>
            <option value="">-- Pilih Nominal --</option>
            <option value="14 Diamonds">14 Diamonds</option>
            <option value="86 Diamonds">86 Diamonds</option>
            <option value="170 Diamonds">170 Diamonds</option>
            <option value="500 Diamonds">500 Diamonds</option>
            <option value="1000 Diamonds">1000 Diamonds</option>
          </select>

          <hr>
          <div class="info">Pastikan data sudah benar sebelum melanjutkan.</div>
          <button type="submit">Lanjutkan</button>
        </form>
      </div>
    </body>
    </html>
    """


if __name__ == '__main__':
    app.run(debug=True)
