# Previsão Ceará — @previsaoce

Pipeline do Ceará baseado no motor do Espírito Santo/Sergipe (mesmo motor da rede: MET Norway, Bira de manhã, Bia à noite, quadro regional HyperFrames, voz Kokoro).

184 municípios em 14 regiões de planejamento (SEFAZ-CE, códigos conferidos no IBGE — `config/regioes.json`). No quadro do Reel, 13 grupos: Sertão dos Crateús e Sertão dos Inhamuns aparecem juntos como "Crateús e Inhamuns". A Grande Fortaleza aparece nas duas edições; as outras regiões se dividem entre manhã e noite. As cidades alternam por rodízio persistente. Coordenadas das sedes: kelvins/municipios-brasileiros (MIT); malha municipal: tbrugz/geodata-br (IBGE).

| Turno | Horário (America/Fortaleza) | Regiões no quadro |
|---|---|---|
| Manhã — Bira, previsão do dia | 6h | Grande Fortaleza, Litoral Leste, Vale do Jaguaribe, Sertão Central, Centro-Sul, Cariri, Maciço de Baturité |
| Resumo de alertas | 14h | Avisos oficiais INMET/Defesa Civil (IDAP) para municípios do CE (IBGE 23); publica só com aviso laranja/vermelho elegível |
| Noite — Bia, amanhã comparado com hoje | 18h | Grande Fortaleza, Litoral Oeste, Litoral Norte, Serra da Ibiapaba, Sertão de Sobral, Crateús e Inhamuns, Sertão de Canindé |

Legendas com palavras-chave naturais, cidades e fontes, sem hashtags. Limite de 120 segundos. Históricos e filas começam vazios. Nenhuma credencial de outro canal foi copiada.

## Situação e conexão

Código preparado; publicação permanece inativa até conexão e validação.  Os horários do GitHub Actions estão preparados, mas dependem de `AUTOMATION_ENABLED=true`; o agendador pode atrasar. Um disparador externo pontual não foi instalado.

Em Settings → Secrets and variables → Actions:

| Tipo | Nome | Valor |
|---|---|---|
| Secret | IG_USER_ID | ID da conta profissional @previsaoce |
| Secret | IG_ACCESS_TOKEN | Token autorizado para essa conta e publicação |
| Variable | EXPECTED_IG_USERNAME | previsaoce |
| Variable | AUTOMATION_ENABLED | false durante os testes; true após validação |
| Variable | IG_CONNECTED_AT | Data real de conexão verificada, ISO 8601 com fuso |

O repositório é público: a mídia vai para a Meta pelos Releases do próprio repositório (sem Cloudinary). Se um dia ficar privado, será preciso `CLOUDINARY_URL`.

1. Cadastrar as credenciais por interface segura; não colocar tokens em arquivos, commits ou mensagens.
2. Executar **Token Health**, conferir status `verified`, destino e identidade.
3. Executar **Piloto Ceará — previsão atualizada (sem publicar)** e conferir MP4, voz, legenda e capa.
4. Executar plantão com simulação e confirmar filtro CE. Simulações não podem publicar.
5. Confirmar hospedagem acessível, registrar IG_CONNECTED_AT e ativar AUTOMATION_ENABLED.

A base mantém uma pausa interna de 96 horas após a conexão, não uma exigência da Meta. A variável IG_LIBERACAO_ANTECIPADA=autorizada permite antecipação somente quando o titular a solicitar. O atendimento aos comentários é uma integração separada e não foi conectado.

## Validação local

```bash
pip install -r requirements/test.txt shapely pillow
python scripts/isolation_guard.py
python -m scripts.validar_estado
python -m scripts.ce.validar_territorio
python -m scripts.sincronizar_marca --check
python -m pytest -q
```
