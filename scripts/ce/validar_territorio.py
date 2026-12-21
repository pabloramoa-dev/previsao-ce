"""Verifica a cobertura municipal e o rodízio cearense."""
import json
from collections import Counter
from pathlib import Path

from src.previsao import config, estado


def main():
    dados = estado.carregar()
    locais = config.load_places()
    cidades = {p["id"]: p for p in locais["locations"] if p["type"] == "city"}
    regioes = Counter(i for r in dados["regioes"] for i in r["ids"])
    territorios = Counter(i for r in dados["territorios"] for i in r["ids"])
    assert regioes == territorios == Counter(cidades.keys())
    assert all(total == 1 for total in regioes.values())
    assert len(cidades) == len({p["ibge"] for p in cidades.values()}) == 184
    assert all(str(p["ibge"]).startswith("23") for p in cidades.values())
    assert len(dados["territorios"]) == 14
    oficial = json.loads(Path("config/regioes.json").read_text(encoding="utf-8"))
    assert {str(m["codigo_ibge"]) for r in oficial["regioes"] for m in r["municipios"]} == {
        str(p["ibge"]) for p in cidades.values()
    }
    malha = json.loads(Path("assets/ce/municipios.geojson").read_text())
    assert {str(f["properties"]["id"]) for f in malha["features"]} == {
        str(p["ibge"]) for p in cidades.values()
    }
    print(f"184 municípios, 14 regiões de planejamento, {len(dados['regioes'])} grupos no quadro.")


if __name__ == "__main__":
    main()
