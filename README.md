# RIME_LaTeX

Typing LaTeX math symbols in RIME.

Press `\` key then input latex symbol's name: `\lambda` will automatically become `λ`.

## Use as standalone input method

Copy the `latex.dict.yaml` and `latex.schema.yaml` to rime's config folder.

Add those lines to `default.custom.yaml`

```
 patch:
  schema_list:
    - schema: latex
```

## Use with other schemas

Type `\lambda` and press Space to enter λ without switching away from your usual input method. This requires a Rime schema with `recognizer` and `matcher`, such as Luna Pinyin or the [Wugniu schemas](https://ngli.github.io/index.html).

Copy `latex.dict.yaml`, `latex.schema.yaml` and [`latex.mixin.yaml`](latex.mixin.yaml) into your Rime user directory. The mixin declares the dependency, so you can leave your schema list unchanged.

Open the host's `<schema_id>.custom.yaml`, for example `luna_pinyin.custom.yaml` or `wugniu_zaonhe.custom.yaml`. For a new file, use the two lines below. For an existing file, add just the indented line under the existing `patch:`, before any final `...`.

```yaml
patch:
  __include: latex.mixin:/patch
```

Redeploy Rime. In Chinese mode, try `\to1` (→), `\^2` (²) or `\[[` (⟦). You can also type a command after uncommitted Chinese input. Pressing Space then commits the current Chinese candidate and the symbol together.

### Existing customizations

For [rimerc](https://github.com/Bambooin/rimerc/blob/a839ba006d0d482b9834e7af7928e95701db1675/luna_pinyin/luna_pinyin.custom.yaml), keep the fuzzy spelling rules and extended dictionary in the same patch. Luna Pinyin Simplified inherits this setting.

```yaml
patch:
  __include: latex.mixin:/patch
  # Keep your existing speller/algebra block here.
  translator/dictionary: luna_pinyin.extended
...
```

Remove the old inline LaTeX configuration before enabling the mixin. If your patch already has an `__include` or edits the translator or dependency lists, merge the relevant entries manually. Repeated keys or conflicting list patches can replace host settings.

For the default preset, append `latex` to `schema/dependencies/+` and `table_translator@latex_input` to `engine/translators/+`, then add these two references under `patch:` in place of the preset include.

```yaml
  recognizer/patterns/latex_input:
    __include: latex.mixin:/pattern
  latex_input:
    __include: latex.mixin:/translator
```

If changing the Luna Pinyin dictionary affects Wugniu reverse lookup, follow the [Wugniu reverse lookup instructions](https://ngli.github.io/使用/反查.html#修改反查词典). For other customizations, see the [Rime schema reference](https://github.com/LEOYoon-Tsaw/Rime_collections/blob/master/Rime_description.md).

### Optional Unicode names in a host schema

Choose one include per host. The last two presets require the matching [Unicode dictionary files](https://github.com/Iey4iej3/rime_latex/tree/8442fefc36e4b13d1f54940b18fa4b4c28b6ee4b). Use the main dictionary and schema from that same revision to keep the mappings consistent.

| Include value | Additional files | Example |
|---|---|---|
| `latex.mixin:/patch` | None | `\lambda` → λ |
| `latex.mixin:/with_unicode_names` | `latex.unicode_names.dict.yaml` and `latex_unicode_names.schema.yaml` | `\rightwardsarrow` gives → |
| `latex.mixin:/with_all` | Both files above plus `latex.unicode_names_conflicts.dict.yaml` and `latex_unicode_names_conflicts.schema.yaml` | `\sun` offers ☼ and ☉ |

Digits normally select candidates. The recognizer accepts a digit after `\^` or `\_`, and the Unicode presets also accept `\dieface1` through `\dieface6` and `\variationselector1`.

To test deployment of all three presets, run `python3 .scripts/test_mixin.py` with PyYAML, `rime_deployer` and Luna Pinyin installed. Set `RIME_DATA_DIR` if the shared data is outside `/usr/share/rime-data`. The test uses small temporary dictionaries for the optional presets.

## RIME_LaTeX's extension to tex symbols

### superscript/subscript
```
\^1 \_1 -> X₁¹
\^a \_b -> Xᵃᵦ
```

> [Unicode doesn't have a full set of super/sub scripts, you probably should use text styles or markup in rich text, instead.](https://www.unicode.org/faq/ligature_digraph.html#Pf8)

### Degree
```
° \degree 
```
### MISC
```
→ \to
⇒ \To
⇛ \TO
```


## Credits

The latex math symbols table sources:

<https://github.com/hubutui/fcitx-table-unicode-latex>
<https://github.com/moebiuscurve/ibus-table-others/blob/master/tables/latex.txt>

## HELP WANTED

* Check if all Unicode math symbols are included.
  + Complete Latex Symbols: <http://tug.ctan.org/info/symbols/comprehensive/symbols-a4.pdf>
  + Unicode <https://en.wikipedia.org/wiki/Mathematical_operators_and_symbols_in_Unicode>

+ Fuzzy match how??
