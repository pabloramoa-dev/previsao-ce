import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def validar():
    data = json.loads((ROOT / 'config/regioes.json').read_text())
    canal = json.loads((ROOT / 'config/canal.json').read_text())
    regions = data['regioes']
    assert data['uf'] == canal['uf'] == 'CE'
    assert canal['instagram'] == 'previsaoce'
    assert len(regions) == 14
    assert len({r['nome'] for r in regions}) == 14
    cities = [m for r in regions for m in r['municipios']]
    codes = [m['codigo_ibge'] for m in cities]
    assert len(cities) == len(set(codes)) == 184
    assert all(len(c) == 7 and c.startswith('23') for c in codes)
    assert all(r['municipios'] for r in regions)
    assert canal['publicacao_ativa'] is False, 'Ativar somente após integrar e validar o publicador'
    print('OK: 14 regiões, 184 municípios únicos, destino @previsaoce, publicação desligada.')
if __name__ == '__main__':
    validar()
