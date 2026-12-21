import importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location('destaques_se',Path(__file__).with_name('destaques_se.py'))
se=importlib.util.module_from_spec(spec)
spec.loader.exec_module(se)

def test_regional():
    city=dict(nome='Propriá',max=34)
    original=dict(tipo='resumo',dados=dict(cidades=[city]))
    beat=se.narrate([original])[0]
    assert 'fala' not in original and beat['fala']=='Em Propriá, a máxima prevista é de 34 graus.'
    p=dict(formato='amanha_no_estado',data_previsao='2026-12-12',dur=11,batidas=[beat],
           cenas=[dict(tipo='quadro',batidas=[0],ini=6,id='q')],palavras=[dict(s=6,w='Propriá,')])
    fc=dict(today=dict(locations=[dict(name='Propriá',max_c=35)]),
            tomorrow=dict(date=p['data_previsao'],locations=[dict(name='Propriá',rain_window={'peak_hour':'15:00'})]))
    snap=dict(forecast=fc)
    row=se.cards(p,snap,False)[0]
    assert row['comparison']=='1°C a menos que hoje' and 'tarde' in row['period']
    assert not se.cards(p,snap,True)[0]['comparison']
    assert se.periodo(dict(rain_mm=0))=='Sem chuva prevista'
    assert se.periodo({})=='Horário indefinido'
    p['cenas']=[]
    assert se.enrich('original',p,snap)=='original'


def test_narracao_multiplas_cidades_sem_inventar_dados():
    rows=[{'nome':'Caucaia','max':30},{'nome':'Fortim','max':29},{'nome':'Potiretama','max':37}]
    beat={'tipo':'resumo','dados':{'cidades':rows},'fala':'faixa','legenda':'faixa'}
    result=se.narrate([beat])[0]
    assert result['fala']=='Em Caucaia, a máxima prevista é de 30 graus. Em Fortim, a máxima prevista é de 29 graus. Em Potiretama, a máxima prevista é de 37 graus.'
    assert result['dados']==beat['dados'] and beat['fala']=='faixa'
    invalid={'tipo':'resumo','dados':{'cidades':[{'nome':'Fortim','max':None}]},'fala':'sem dado'}
    assert se.narrate([invalid])[0]==invalid
