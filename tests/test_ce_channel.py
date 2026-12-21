"""Regressões específicas do destino e filtros do Ceará."""
import datetime as dt
from pathlib import Path
import yaml
from plantao_ce import coletar, renderizar, simulacao


def test_cadastro_ce_e_filtro_inmet(monkeypatch):
    places = coletar.locais()
    assert len(places) == 184
    assert all(str(p['ibge']).startswith('23') for p in places)
    requested = []
    class Response:
        def json(self):
            return {'hoje':[{'id':1,'municipios':'Vitória - ES (3205309)'},
                            {'id':2,'municipios':'Fortaleza - CE (2304400)'}], 'futuro':[]}
        content=b'<alert xmlns="urn:oasis:names:tc:emergency:cap:1.2"><status>Test</status></alert>'
    def get(url,params=None):
        requested.append(url)
        return Response()
    monkeypatch.setattr(coletar,'obter',get)
    coletar.avisos_inmet(dt.datetime.now(dt.timezone.utc))
    assert any(u.endswith('/2') for u in requested)
    assert not any(u.endswith('/1') for u in requested)


def test_legenda_alerta_ce_sem_hashtags(tmp_path,monkeypatch):
    monkeypatch.setattr(renderizar,'OUT',tmp_path)
    script=renderizar.roteiro(simulacao.consulta_simulada())
    assert '@previsaoce' in script['legenda']
    assert '#' not in script['legenda']
    assert script['simulacao'] is True


def test_identidade_e_historia_isoladas():
    config=yaml.safe_load(Path('config/estado.yaml').read_text())
    assert config['handle']=='previsaoce'
    assert config['uf']=='CE'
    assert not any(config['hashtags'].values())
    assert config['duracao_max_s']==120
