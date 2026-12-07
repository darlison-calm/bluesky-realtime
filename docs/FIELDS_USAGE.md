# Campos das mensagens do Jetstream

Operação: update

Aviso: a operação `update` existe, mas é rara. O `main.py` atual trata um `update` como um post novo.

## Envelope

Toda mensagem tem duas chaves no nível de cima:

| Campo | Tipo | Exemplo | Significado |
|---|---|---|---|
| `$type` | str | `network.bsky.jetstream.subscribeEvents#commit` | Tipo do evento |
| `payload` | dict | | Os dados do evento |

## Campos de `payload`

"Presença" é a parte das mensagens daquela operação que tem o campo.

| Campo | Tipo | `create` | `delete` | Significado |
|---|---|---|---|---|
| `$type` | str | 100% | 100% | Tipo do evento (igual ao do envelope) |
| `operation` | str | 100% | 100% | `create`, `update` ou `delete` |
| `collection` | str | 100% | 100% | Sempre `app.bsky.feed.post`, por causa da assinatura |
| `did` | str | 100% | 100% | Identificador da conta que publicou |
| `rkey` | str | 100% | 100% | Chave do registro dentro da conta |
| `seq` | int | 100% | 100% | Número sequencial do stream |
| `rev` | str | 100% | 100% | Revisão do repositório da conta depois desta alteração |
| `time` | str | 100% | 100% | Data e hora do evento (ISO 8601, UTC) |
| `witnessedAt` | str | 100% | 100% | Data e hora em que o Jetstream viu o evento (ISO 8601, UTC) |
| `cid` | str | 100% | 0% | Hash do conteúdo do registro |
| `record` | dict | 100% | 0% | O post em si |

Notas:
- Um `delete` só tem `did` e `rkey` para identificar o post. Ele não tem `record` nem `cid`.
- Na amostra, `time` e `witnessedAt` tiveram o mesmo valor. A diferença entre os dois ainda não está confirmada.

## Campos de `payload.record`

| Campo | Tipo | Presença em `create` | Significado |
|---|---|---|---|
| `$type` | str | 100% | Sempre `app.bsky.feed.post` |
| `text` | str | 100% | Texto do post. Pode ser vazio (por exemplo, um post só com imagem) |
| `createdAt` | str | 100% | Data e hora que o app do autor declarou. O app do autor define esse valor, então ele pode estar errado |
| `langs` | list | 86,9% | Idiomas que o app do autor declarou |
| `reply` | dict | 48,2% | Existe quando o post é uma resposta. Tem `root` e `parent` |
| `embed` | dict | 39,8% | Conteúdo anexado: imagens, link externo, vídeo ou citação de outro post |
| `facets` | list | 23,4% | Partes marcadas do texto: menções, links e hashtags |
| `labels` | dict | 0,8% | Rótulos que o próprio autor colocou no post |
| `tags` | list | 0,3% | Hashtags fora do texto |

Aviso: `langs` falta em 13,1% dos posts. Use `.get()` para ler esse campo.

### Subcampos de `embed`

O campo `embed.$type` diz o tipo do anexo.

| Subcampo | Presença em `create` | Conteúdo |
|---|---|---|
| `images` | 14,3% | Lista de imagens |
| `external` | 14,2% | Link externo com título e descrição |
| `record` | 8,3% | Citação de outro post |
| `video` | 3,0% | Vídeo |
| `media` | 0,9% | Mídia junto com uma citação |

### Campos raros

Alguns apps e pontes adicionam campos próprios. Cada um apareceu em menos de 1% dos posts:
`bridgyOriginalText`, `bridgyOriginalUrl`, `community.lexicon.meta.links`, `via`, `actor`, `allow`, `hiddenReplies`, `external`.

## Campos derivados

| Campo | Como montar |
|---|---|
| Link do post no app | `https://bsky.app/profile/{did}/post/{rkey}` |
| AT URI do post | `at://{did}/app.bsky.feed.post/{rkey}` |

O link do app serve para pessoas. Um feed aponta para o post com o AT URI.

## Uso de cada campo

Legenda: **S** = sim, **talvez** = depende de uma decisão futura, vazio = não.

| Campo | Filtrar | Devolver no feed | Analisar depois | Motivo |
|---|---|---|---|---|
| `did` | | S | S | Parte do AT URI. Na análise, só para contar autores diferentes, não para montar perfis |
| `rkey` | | S | S | Parte do AT URI |
| AT URI (derivado) | | S | S | Identifica o post sem confusão. É a chave para achar o post quando o `delete` chegar |
| `operation` | S | | | Decide o caminho: guardar (`create`), substituir (`update`) ou remover (`delete`) |
| `text` | S | | S | Base do filtro por termos, dos embeddings e dos tópicos |
| `langs` | S | | S | Filtro de idioma. Falta em alguns dos posts, então o filtro precisa de uma regra para esse caso |
| `facets` | talvez | | talvez | As hashtags e os links estão aqui. Podem ajudar o filtro por termos |
| `tags` | talvez | | talvez | Hashtags fora do texto |
| `reply` | talvez | | S | Indica se o post é uma resposta. Uma decisão futura define se as respostas aparecem no feed |
| `embed.$type` | talvez | | S | Indica o tipo de anexo. Um post só com imagem pode ter `text` vazio |
| `labels` | talvez | | | Rótulos do próprio autor (por exemplo, conteúdo adulto). O uso depende de uma decisão futura |
| `createdAt` | | S | S | Data que o autor declarou. Serve para ordenar o feed e para descartar posts antigos. Pode estar errada |
| `time` | | | S | |
| `witnessedAt` | | | talvez | Na amostra, igual a `time`. Guarde só um dos dois até confirmar a diferença |
| `seq` | | | | Não vai para o post guardado. Pode servir de cursor para reconectar. Confirme na documentação do Jetstream |
| `cid` | | | talvez | Identifica a versão do conteúdo. Ajuda a perceber um `update` |
| `collection`, `$type`, `rev` | | | | Sempre iguais ou sem uso no projeto |
| Campos raros | | | | Menos de 1% dos posts e específicos de alguns apps |

Notas:
- O feed devolve só o AT URI. O app do Bluesky busca o texto e a imagem. Por isso, a coluna "Devolver no feed" é curta.
- O `delete` traz só `did` e `rkey`. Se você guarda o AT URI, você encontra o post apagado com uma busca simples.
- As datas são texto em ISO 8601. Converta para `datetime` antes de comparar.
