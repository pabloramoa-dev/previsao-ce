"""Coleta de previsão para os 184 municípios, sem publicar."""
import csv
import io
import json
import datetime as dt
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parents[1]

def download(url):
    with urlopen(url, timeout=90) as response:
        return response.read()

def main():
    catalog = json.loads((ROOT / "config/regioes.json").read_text())
    rows = csv.DictReader(io.StringIO(download("https://raw.githubusercontent.com/kelvins/municipios-brasileiros/main/csv/municipios.csv").decode("utf-8-sig")))
    coords = {r["codigo_ibge"]: (float(r["latitude"]), float(r["longitude"])) for r in rows}
    cities = [(region["nome"], city) for region in catalog["regioes"] for city in region["municipios"]]
    assert len(cities) == 184
    output = []
    for start in range(0, len(cities), 20):
        batch = cities[start:start+20]
        points = [coords[str(c["codigo_ibge"])] for _, c in batch]
        params = dict(latitude=",".join(str(p[0]) for p in points), longitude=",".join(str(p[1]) for p in points), daily="temperature_2m_max,temperature_2m_min,precipitation_sum,weather_code,wind_gusts_10m_max", timezone="America/Fortaleza", forecast_days=3)
        data = json.loads(download("https://api.open-meteo.com/v1/forecast?" + urlencode(params)))
        if isinstance(data, dict):
            data = [data]
        if len(data) != len(batch):
            raise RuntimeError("Resposta incompleta")
        for (region, city), forecast in zip(batch, data):
            daily = forecast["daily"]
            if any(v is None for values in daily.values() for v in values):
                raise RuntimeError("Previsão incompleta: " + city["nome"])
            output.append(dict(regiao=region, municipio=city, daily=daily))
    target = ROOT / "output"
    target.mkdir(exist_ok=True)
    (target / "previsao.json").write_text(json.dumps(dict(fonte="Open-Meteo", gerado_em=dt.datetime.now(dt.timezone.utc).isoformat(), municipios=output), ensure_ascii=False, indent=2))
    print("Coleta concluída:", len(output), "municípios")

if __name__ == "__main__":
    main()
