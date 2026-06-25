# ckanext-ourem

Extensão de tema CKAN para o portal de Dados Abertos do Município de Ourém.
Compatível com **CKAN 2.10** (Bootstrap 5).

## Estrutura

```
ckanext-ourem/
├── ckanext/ourem/
│   ├── plugin.py                          # Plugin principal (helpers)
│   ├── templates/
│   │   ├── base.html                      # Injeta CSS e fontes globais
│   │   ├── header.html                    # Navbar com branding CMO
│   │   ├── footer.html                    # Rodapé vermelho institucional
│   │   ├── home/
│   │   │   └── index.html                 # Homepage completa
│   │   └── snippets/
│   │       └── ourem_dataset_card.html    # Card de dataset
│   └── public/
│       ├── ourem.css                      # Folha de estilos principal
│       └── images/
│           ├── castelo-ourem.jpg          # ⚠️ COLOCAR FOTO DO CASTELO AQUI
│           ├── ourem-logo.png             # Logótipo CMO (fundo branco)
│           ├── ourem-logo-white.png       # Logótipo CMO (versão branca)
│           └── ourem-brasao.png           # Brasão municipal
└── setup.py
```

## Instalação

### 1. Instalar a extensão

```bash
cd /usr/lib/ckan/default/src/
git clone https://github.com/cm-ourem/ckanext-ourem.git
cd ckanext-ourem
pip install -e .
```

### 2. Ativar no ckan.ini

```ini
ckan.plugins = ... ourem_theme
```

### 3. Adicionar imagens

Coloca na pasta `ckanext/ourem/public/images/`:

| Ficheiro | Descrição |
|---|---|
| `castelo-ourem.jpg` | Foto panorâmica do Castelo de Ourém (mín. 1920×600 px) |
| `ourem-logo.png` | Logótipo oficial CMO (fundo transparente ou branco) |
| `ourem-logo-white.png` | Versão branca do logótipo (para o footer) |
| `ourem-brasao.png` | Brasão municipal (fundo transparente, PNG) |

### 4. Reiniciar o CKAN

```bash
sudo supervisorctl restart ckan-uwsgi:*
# ou com Docker:
docker compose restart ckan
```

## Personalização

### Cores
As cores estão em variáveis CSS no topo de `public/ourem.css`:
```css
:root {
  --ou-vermelho:       #9b1c1c;   /* cor principal */
  --ou-vermelho-escuro:#7f1d1d;
  --ou-cinza-fundo:    #f8f8f6;
}
```

### Grupos/Temas da homepage
Os grupos são lidos automaticamente do CKAN via `group_list`.
Cria grupos no painel de administração (`/group/new`) — aparecem automaticamente na homepage ordenados por número de datasets.

### Links de pesquisa rápida (hero)
Edita `templates/home/index.html` na secção `.ourem-search-hints`.
