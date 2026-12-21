# Previsão Ceará — @previsaoce

Repositório em preparação. Cadastro estadual completo: **184 municípios, 14 regiões**.

## Estado real da implantação

- Identidade, catálogo regional e validação: implementados.
- Validação automática no GitHub Actions: configurada para push, PR e execução manual.
- Coleta meteorológica piloto: workflow de validação e coleta existente; roteiro, Bia/Bira, renderização, alertas oficiais e publicação ainda não integrados.
- Nenhum agendamento de publicação ativo. Nenhuma credencial copiada de outro canal.

## Cobertura

| Região | Municípios |
|---|---:|
| Cariri | 29 |
| Centro-Sul | 13 |
| Grande Fortaleza | 19 |
| Litoral Leste | 6 |
| Litoral Norte | 13 |
| Litoral Oeste/Vale do Curu | 12 |
| Maciço de Baturité | 13 |
| Serra da Ibiapaba | 9 |
| Sertão Central | 13 |
| Sertão de Canindé | 6 |
| Sertão de Sobral | 18 |
| Sertão dos Crateús | 13 |
| Sertão dos Inhamuns | 5 |
| Vale do Jaguaribe | 15 |

A lista completa, com códigos IBGE, está em `config/regioes.json`.
Regionalização transcrita da [SEFAZ Ceará](https://suanotatemvalor.sefaz.ce.gov.br/ajuda/), com conferência dos 184 códigos e nomes na API oficial do IBGE. Regiões de planejamento são a divisão editorial; não substituem regiões meteorológicas da FUNCEME.

## Próxima etapa: automação de produção

1. Integrar e testar o motor de coleta, roteiro e vídeo do modelo escolhido. Validar previsões de todas as regiões e rodízio de municípios.
2. Integrar FUNCEME, INMET e Defesa Civil; deduplicar avisos e publicar apenas alertas vigentes pertinentes ao Ceará.
3. Implementar publicador com conferência do ID e username `previsaoce`, controle de duplicidade e recuperação de falhas.
4. Cadastrar `CE_IG_USER_ID` e `CE_IG_ACCESS_TOKEN` em Settings → Secrets and variables → Actions, sem expor valores no código ou logs.
5. Produzir piloto sem publicar; depois validar publicação real antes de ligar horários de 6h/18h e um resumo consolidado de alertas vigentes por dia às 14h, no fuso America/Fortaleza.

Padrões previstos: Bira/Bia, vertical 1080×1920, até 120 segundos, legenda SEO sem hashtags e CTA “Comente sua cidade”. Os horários de produção ainda não possuem workflows executáveis.

## Validação local

```sh
python scripts/validar.py
```
