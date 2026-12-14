# Como atualizar o site

O GitHub Pages monta o site automaticamente (Jekyll). Você continua editando HTML.

## Onde fica cada coisa

| Quero mudar...                         | Arquivo                          |
|----------------------------------------|----------------------------------|
| Menu (vale para todas as páginas)       | `_includes/masthead.html`        |
| Barra lateral com foto e links          | `_includes/author-profile.html`  |
| Rodapé (vale para todas as páginas)     | `_includes/footer.html`          |
| Cores, fontes, espaçamentos             | `css/style.css` (cor: `--accent`) |
| Conteúdo de uma página                  | o próprio `.html` (ex.: `publications.html`) |
| Lista de disciplinas                    | `teaching.html`                  |

## Anatomia de uma página

Todo arquivo de página começa com este cabeçalho (não apague):

    ---
    layout: default
    title: "Publications"
    section: publications
    ---

Abaixo dele vem só o conteúdo em HTML. `section` diz qual item do menu fica
destacado (home, publications, research, teaching, students, service, misc).

## Tarefas comuns

- **Novo artigo:** em `publications.html`, copie uma linha `<li>...</li>` da seção certa e troque o texto.
- **Nova disciplina:** copie `adaptive_filtering.html` com outro nome, troque o conteúdo e acrescente um `<li>` em `teaching.html`.
- **Novo aluno:** em `students_theses.html`, copie uma linha `<li>` da lista certa.

## Ver antes de publicar (opcional)

    python preview.py

e abra `_preview/index.html` no navegador. A pasta `_preview` não é publicada.
