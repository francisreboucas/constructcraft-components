# Como contribuir · Contributing

Contribuições de componentes são muito bem-vindas. *Component contributions are very welcome; the rules below apply in any language.*

## Duas formas de enviar um componente

**1. Fonte JSON (preferida).** Crie `sources/<pasta>/<nome-do-arquivo>.json`:

```json
{
  "component": "Nome do componente",
  "def": {
    "kind": "Furniture",
    "params": [{ "name": "Largura", "value": 1.2, "kind": "Length", "instance": false }],
    "items": [
      {
        "name": "Tampo",
        "material": "Madeira",
        "in_plan": true,
        "shape": { "Box": { "x": "-Largura / 2", "y": "-0.4", "z": "0.72", "width": "Largura", "depth": "0.8", "height": "0.03" } }
      }
    ]
  },
  "types": [
    { "name": "Nome do tipo 120", "values": {}, "info": { "description": "…" } },
    { "name": "Nome do tipo 160", "values": { "Largura": 1.6 }, "info": { "description": "…" } }
  ],
  "materials": [{ "name": "Granito", "color": [70, 70, 75] }]
}
```

`def` tem a mesma forma do `params.def` que o `type_get` do ConstructCraft mostra; as peças (`Box`, `Cylinder`, `Extrusion`, `Profile`, `Revolution`) e as expressões estão descritas no comando [`component_create`](https://github.com/francisreboucas/constructcraft/blob/main/docs/commands.md#component_create). `materials` só é preciso para materiais que o template do ConstructCraft não tem (Alvenaria, Reboco, Concreto, Madeira, Vidro, Gesso, Telha cerâmica, Contrapiso, Tecido, Louça, Aço, PVC).

Depois rode `python tools/build.py --ccad caminho/do/ccad` e inclua no commit a fonte, o `.ccomp` gerado e o catálogo atualizado.

Em seguida rode `python tools/thumbnails.py --ccad caminho/do/ccad`: ele desenha a miniatura dos componentes novos ou alterados em `thumbnails/<pasta>/<nome>.png` e põe o campo `thumbnail` no `catalog.json`. Inclua no commit o PNG, o `thumbnails/manifest.json` e o catálogo. *After building, run `tools/thumbnails.py` and commit the PNG, the manifest and the catalog.*

**2. Arquivo salvo pelo app.** Modele o componente no editor do ConstructCraft, salve-o como arquivo (`component_save`) em `components/<pasta>/`, rode o build para validar e atualizar o catálogo, e envie. Prefira a fonte JSON quando puder: ela é mais fácil de revisar.

## Convenções

- **Pastas**: `furniture`, `casework`, `plumbing`, `electrical`, `lighting`, `planting`, `doors`, `windows`, `railings`, `vehicles`, `site`, `signage`, `fire`, `people`. Arquivos em minúsculas com hífens, sem acentos: `pia-cozinha.json`.
- **Origem e eixos**: metros; origem no ponto de inserção, X para a direita, Y para o fundo (a parede), Z para cima. Móveis e louças centrados na origem, com o lado encostado à parede em +Y. Dispositivos de parede ocupam `y` de `-Profundidade` a `0` e começam em `z = 0` (o ConstructCraft aplica a altura de montagem). Luminárias de teto ficam abaixo de `z = 0`. Vegetação fica com o tronco na origem e a base no chão (`z = 0`). Guarda-corpos são trechos retos ao longo de X, centrados na origem, com a linha em `y = 0` e a base no piso; o `Comprimento` é de instância. Veículos ficam com as rodas no chão (`z = 0`), a frente para -Y e a origem no meio do entre-eixos.
- **Área externa e sinalização**: as fontes de `sources/site/`, `sources/signage/`, `sources/fire/` e as barras de apoio de `sources/furniture/` saem de `tools/site.py` (scripts em `tools/site/`); altere o gerador, não o JSON. Placas olham para -Y, com o poste atrás. Os equipamentos de incêndio de parede ficam com o fundo na parede (`y = 0`) e a base na altura do parâmetro de instância `Elevacao`; os de teto ficam abaixo de `z = 0`. Elementos de piso ficam com a base em `z = 0`, o trânsito correndo ao longo de Y (o condutor chega por -Y) e a pintura com 3 mm. Textos, escolhas e materiais de um script valem para todos os tipos (o `.ccomp` guarda só números por tipo); deixe-os editáveis por elemento com `instance = true`. Um material usado só pelo script não vai no `.ccomp`: ele precisa ser o material da peça de script ou de uma peça comum.
- **Pessoas do Citizen NPC Pack**: as fontes `sources/people/cidadao-*.json` saem de `tools/pessoas_glb.py` a partir do .glb do pacote (00amza, Sketchfab, CC BY 4.0, baixe pelo link do README): `python tools/pessoas_glb.py caminho/do/pacote.glb`. O script também credita o autor no `authors.json`; mantenha esse crédito em qualquer alteração.
- **Paisagismo**: as fontes de `sources/planting/` saem de `tools/vegetation.py`; altere o gerador, não o JSON. Cada espécie é uma malha fixa no porte adulto, por isso é um componente próprio com um tipo (o ConstructCraft guarda uma definição por componente). O nível grosseiro mostra a silhueta leve de `tools/vegetation_coarse.py` e os níveis médio e fino a planta detalhada de `tools/vegetation_detail.py`, cuja quantidade de folhas sai da área da copa (`budget`): suba o teto (`cap`) com cuidado, porque cada vértice ocupa cerca de 140 bytes no `.ccomp`. Gramado, canteiros e vasos de paredes retas são peças paramétricas.
- **Parâmetros**: nomes em português, sem acentos nem espaços (`Largura`, `Profundidade`, `Altura`, `Elevacao`). Marque `instance: true` só no que muda por elemento (altura de instalação, queda de pendente).
- **Tipos**: um componente com vários tamanhos é melhor que vários componentes. O nome do tipo diz o tamanho (`Balcão 80 cm`).
- **Nomes únicos**: o componente e os tipos não podem repetir nomes do template do ConstructCraft; o build avisa.
- **MEP**: louças com `mep.Fixture` (UHC pela NBR 8160, peso pela NBR 5626, `hot_water`); dispositivos com `mep.Device` (`Outlet`, `DedicatedOutlet`, `Switch`, `CeilingLight`, `WallLight`, `Panel`) e a potência em VA. A potência e as UHC valem para todos os tipos do componente: potências diferentes pedem componentes diferentes.
- **Fabricantes**: componentes genéricos ficam com `manufacturer` vazio. Componentes de um fabricante real só com medidas públicas do catálogo dele, `manufacturer`, `model` e `url` preenchidos, e sem logotipos ou imagens dele.
- **Autoria**: o catálogo e o visualizador mostram o autor de cada componente. Para assinar o seu, acrescente `"<pasta>/<nome-do-arquivo>": "Seu Nome"` em `components` no [`authors.json`](authors.json); sem isso vale o autor em `default`.
- **Inglês**: nomes de componentes e tipos ficam em português, porque são os que os comandos do ConstructCraft recebem. O nome em inglês e as descrições em inglês ficam em [`i18n/en.json`](i18n/en.json), na chave `"<pasta>/<nome-do-arquivo>"`: `name`, `description` (vale para todos os tipos) e, quando um tipo tem descrição própria, `types` com o nome do tipo em português. O build gera o [`CATALOG.en.md`](CATALOG.en.md) e põe `component_en` e `description_en` no `catalog.json`; faltar a tradução não quebra o build, só aparece no aviso final, mas um tipo renomeado ou removido precisa sair do arquivo. *English names and descriptions go in `i18n/en.json`, keyed by `<folder>/<file-name>`; type names stay in Portuguese. Missing English is only noted by the build; stale keys fail it.*
- **Licença**: ao contribuir, você concorda em licenciar sua contribuição sob [CC BY 4.0](LICENSE) e declara que tem o direito de fazê-lo.

## Pull requests

O CI (`Validate`) gera os componentes a partir das fontes com o ConstructCraft fixado, carrega cada `.ccomp` num projeto novo e confere se o catálogo está atualizado. Um PR só entra com o CI verde.

O [visualizador online](https://3dcrafthouse.constructcraft.net/) inclui os componentes novos sozinho, a partir do `catalog.json`, quando o PR entra na `main`: não é preciso mexer em `viewer/`. *The online viewer picks up new components from `catalog.json` on merge; there is nothing to do in `viewer/`.*
