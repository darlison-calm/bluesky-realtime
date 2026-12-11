# Amostra falsa de mensagens

`events_fake.jsonl` tem 15 mensagens escritas à mão, no mesmo formato das mensagens reais do Jetstream.

Todos os dados são falsos:
- `did`: `did:plc:fake...`
- `rkey`: `fakerkey...`
- `cid`, `rev` e `ref` de imagem: começam com `fake`
- links: `example.com`

Por isso, este arquivo pode ir para o Git. As gravações reais ficam em `data_sample/`, fora do Git.

## Casos

| Linha | Operação | Caso |
|---|---|---|
| 1 | `create` | Post em português com hashtag em `facets` (`#dbt`) |
| 2 | `create` | Post em português com maiúsculas e acentos (`AIRFLOW`, `DBT`) |
| 3 | `create` | Post em português sem `langs` |
| 4 | `create` | Post em inglês, fora do assunto |
| 5 | `create` | Post com dois idiomas em `langs` (`pt` e `en`) |
| 6 | `create` | Resposta ao post da linha 2 (campo `reply`) |
| 7 | `create` | Post só com imagem e `text` vazio |
| 8 | `create` | Post com rótulo do próprio autor (`labels`) |
| 9 | `create` | Post com link externo (`embed.external`) |
| 10 | `create` | Post de ponte (`bridgyOriginalText`), sem `langs` |
| 11 | `create` | `createdAt` antigo e em outro formato (`+00:00` no lugar de `Z`) |
| 12 | `create` | Hashtags fora do texto (`tags`) |
| 13 | `update` | Edição do post da linha 1 (mesmo `did` e `rkey`) |
| 14 | `delete` | Exclusão do post da linha 2 |
| 15 | `delete` | Exclusão de um post que não está na amostra |
