from flask import Flask, render_template
import sqlite3
from collections import Counter
import requests

app = Flask(__name__)

@app.route("/")
def index():

    conn = sqlite3.connect("alerts.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM alerts")

    alerts = cursor.fetchall()

    total_alerts = len(alerts)

    ips = [alert[3] for alert in alerts]

    ip_counts = Counter(ips)

    labels = list(ip_counts.keys())
    values = list(ip_counts.values())

    # informações dos IPs
    ip_info = {}

    for ip in ip_counts.keys():

        try:

            response = requests.get(f"http://ip-api.com/json/{ip}")

            data = response.json()

            country = data.get("country", "Desconhecido")
            city = data.get("city", "Desconhecida")
            isp = data.get("isp", "Desconhecido")

            ip_info[ip] = {
                "country": country,
                "city": city,
                "isp": isp
            }

        except:

            ip_info[ip] = {
                "country": "Erro",
                "city": "Erro",
                "isp": "Erro"
            }

    conn.close()

    return render_template(
        "index.html",
        alerts=alerts,
        total_alerts=total_alerts,
        labels=labels,
        values=values,
        ip_info=ip_info
    )

app.run(debug=True)