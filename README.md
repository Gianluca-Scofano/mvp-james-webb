# Onde o James Webb gasta o seu tempo

MVP da disciplina de Análise de Dados e Boas Práticas (pós-graduação PUC-Rio): análise exploratória e pré-processamento das agendas semanais de observação do Telescópio Espacial James Webb (JWST), de julho de 2022 a dezembro de 2026.

**[Abrir o notebook no Google Colab](https://colab.research.google.com/github/Gianluca-Scofano/mvp-james-webb/blob/main/MVP_James_Webb.ipynb)** · [ver o notebook no GitHub](MVP_James_Webb.ipynb)

## Perguntas

- **H1:** a fatia do tempo de ciência do telescópio dedicada a exoplanetas cresce de 2022 para 2026?
- **H2:** uma visita de exoplaneta dura muito mais que uma visita de imageamento de galáxia?

Cada linha da base preparada é uma visita agendada, a unidade de agendamento do JWST. O objetivo é descritivo; a base também fica pronta para uma regressão futura da duração da visita. Nenhum modelo é treinado.

## Resultados

- **H1 não se sustenta.** Nos quatro anos completos (de julho a junho, de 2022-23 a 2025-26), a fatia dos exoplanetas nas horas de ciência agendadas fica entre 12,3% e 15,5%, sem tendência de alta. O maior valor é o do primeiro ano.
- **H2 se sustenta.** A visita típica de exoplaneta dura 3,87 h (mediana), contra 0,83 h de uma visita de imageamento de galáxia, cerca de 4,7 vezes mais. A comparação é descritiva, sem teste estatístico.

As horas são as da agenda, e não as efetivamente executadas, e a marcação de exoplaneta depende das palavras-chave de cada proposta. Os detalhes e as demais limitações estão na seção 6 do notebook.

## Dados

| | |
|---|---|
| Fonte | Space Telescope Science Institute (STScI), [JWST Observing Schedules](https://www.stsci.edu/jwst/science-execution/observing-schedules) |
| Versão | 244 agendas listadas na página em 19/12/2026, de 10/07/2022 a 28/12/2026 |
| Arquivo | [`dados/agendas_jwst_2022-07-10_a_2026-12-28.zip`](dados/agendas_jwst_2022-07-10_a_2026-12-28.zip), com os arquivos `.txt` originais sem alteração (0,7 MB) |
| Condições de uso | Material do STScI produzido para a NASA, de uso livre como domínio público, com o pedido de citar NASA e STScI ([copyright](https://www.stsci.edu/copyright)). Sem dados pessoais. |
| Coleta | [`scripts/baixar_agendas.py`](scripts/baixar_agendas.py) refaz o download. A página ganha uma agenda nova por semana, então uma coleta nova traz arquivos mais recentes que os desta versão. |

O notebook lê o `.zip` direto deste repositório pelo endereço `raw.githubusercontent.com`, sem conta nem credencial.

## Como executar

**No Colab:** abra o link acima e use *Ambiente de execução → Executar tudo*. Não é preciso instalar nada nem enviar arquivos.

**Na sua máquina:**

```bash
pip install -r requirements.txt jupyter
jupyter notebook MVP_James_Webb.ipynb
```

A execução completa leva menos de um minuto e precisa de internet para baixar os dados. A semente das divisões aleatórias está fixada no notebook (`SEMENTE = 42`).

## Estrutura

```
MVP_James_Webb.ipynb      notebook do trabalho (relatório, código e resultados)
dados/                    agendas originais do STScI, compactadas
scripts/baixar_agendas.py coleta das agendas na página do STScI
requirements.txt          dependências
```

## O que o notebook faz

1. Lê as agendas de largura fixa e preserva uma visão de origem, sem alteração.
2. Diagnostica tipos, ausências, duplicidades, inconsistências (semanas com mais de 168 h agendadas, visitas sobrepostas) e valores extremos.
3. Analisa a distribuição da duração e a divisão do tempo de ciência por categoria de alvo e por ano.
4. Registra quatro decisões de pré-processamento, com comparação de alternativas: junção das linhas de continuação (D1), tratamento das agendas revisadas (D2), regra para marcar exoplanetas (D3) e divisão por programa com codificação ajustada só no treino (D4).
5. Responde às hipóteses e lista limitações e próximos passos.

## Dependências

Python 3.12, `pandas`, `numpy`, `matplotlib` e `scikit-learn`, todas já instaladas no Colab. O notebook foi executado do início ao fim com pandas 2.2.2, numpy 2.0.2, matplotlib 3.10.0 e scikit-learn 1.6.1, e também com pandas 3.1, numpy 2.5, matplotlib 3.11 e scikit-learn 1.10, com os mesmos resultados.

## Autor

Gianluca Scofano · PUC-Rio, 2026
