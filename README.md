# Missões

O arquivo [`missoes.json`](missoes.json) contém as missões diárias. O workflow
do GitHub Actions embaralha a lista `diarias` diariamente, salva a nova ordem
no repositório e publica o JSON no GitHub Pages.

Na primeira vez, habilite o GitHub Pages em **Settings → Pages → Build and
deployment → Source → GitHub Actions**. Depois que uma execução do workflow
terminar com sucesso, o arquivo fica disponível em:

https://luizgustavosoaresdias245-del.github.io/missoes/missoes.json

Para conferir, abra **Actions** e verifique se a execução mais recente de
“Reorganizar missões e publicar no Pages” terminou com sucesso. Depois abra a
URL acima e confirme que `diarias` contém itens no formato
`[id, nome, descrição, medida, meta, XP]`, com `meta` e `XP` entre 1 e 60.
Também é possível disparar uma execução manual pela opção **Run workflow**.