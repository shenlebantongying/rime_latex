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

## Mathematical commands

The default dictionary includes all 2448 commands from the unicode-math
0.8r symbol table and 237 additional commands. In dictionary version 0.3,
`\setminus` now produces ∖ (U+2216), matching `\smallsetminus`.
Use `\reversesolidus` for the previous character ⧵ (U+29F5).
In standalone mode, `-` and `=` are part of commands such as `\->` and
`\^=`. Use Page Up and Page Down to navigate the candidate list.

## Optional Unicode names

`latex.unicode_names.dict.yaml` adds 2729 codes such as `\rightwardsarrow`
for →. Codes use the lowercase Unicode name without spaces or hyphens.
The 64 exact matches already in `latex` are commented out. Four codes
with different meanings are kept in `latex.unicode_names_conflicts.dict.yaml`.

Both options are off by default. For each option you want, copy the two
files listed below to the Rime config folder alongside the main files.

| Option | Dictionary | Build dependency |
|---|---|---|
| Extra names | `latex.unicode_names.dict.yaml` | `latex_unicode_names.schema.yaml` |
| Alternative candidates for `\breve`, `\reversesolidus`, `\sun`, `\tilde` | `latex.unicode_names_conflicts.dict.yaml` | `latex_unicode_names_conflicts.schema.yaml` |

In `latex.schema.yaml`, remove the leading `#` from `dependencies:` and
the matching pair of lines for each option. Keep the indentation.

* Extra names use `- latex_unicode_names` and `- table_translator@unicode_names`.
* Alternative candidates use `- latex_unicode_names_conflicts` and
  `- table_translator@unicode_names_conflicts`.

Redeploy Rime. Only `latex` needs to be in the schema list.

## Use with other schemas

For instance, to use with 朙月拼音（简化字）, in `luna_pinyin.custom.yaml` (`luna_pinyin_simp.custom.yaml`)

```yaml
patch:
# type '\' will pull in English punctuation, so need to switch to Chinese punctuation
  switches/+:
    - name: ascii_punct # 
      states: [ ¥, $ ]
      reset: 0
# make '\' go into the candidate box
  speller/alphabet: zyxwvutsrqponmlkjihgfedcba\\
# or customize punctuator to make '\' go into the candidate box like below(please uncomment yourself)
#  punctuator/half_shape:
#    "\\": ["\\"]
#  punctuator/full_shape:
#    "\\": ["、", "＼"]

  engine/+:
    translators/+:
      - table_translator@latex_input

# meaning of the regex: ^ (start of line), \\(the starting \), .+(any char 1 or more time), $(end)
# first '\\' is recognized as a symbol(half_shape or full_shape). double '\\' make it to be recognized as a pattern
# translator's prefix will consume one '\\'. so user only type once '\' key, only recognize uppercase and lowercase letters, so you can use the number keys to select words.
  "recognizer/patterns/latex_input": "^\\\\[a-zA-Z^_]+$"
  schema/dependencies/+:
    - latex
  latex_input:
    tag: latex_input
    dictionary: latex
    prefix: "\\"
    enable_sentence: false
    enable_completion: true # enable autocomplete
    enable_user_dict: true # enable word frequency,  use with user_dict
    user_dict: custom_latex_user # generate a file name custom_latex_user.txt
    db_class: tabledb
    tips: "[LaTeX]"
```

Note: due to the complexity of mixing rime schemas, you may need extra efforts to mix RIME_LaTeX with arbitrary other schema.

rime schema's reference: <https://github.com/LEOYoon-Tsaw/Rime_collections/blob/master/Rime_description.md>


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


## Maintaining the dictionary

Edit local commands above the generated section of `latex.dict.yaml`.
The generator keeps local aliases, comments out conflicting local mappings
and appends missing unicode-math commands. Keep the final `# no comment`
directive so Rime reads the literal number sign as a symbol.

Run the following from the repository root with Python 3.9 or later.

```sh
# Check format and duplicate codes without TeX
.scripts/check.sh
# Regenerate using the table located by kpsewhich
python3 .scripts/generate.py
# Verify upstream coverage and the Rime compile/decompile round trip
.scripts/check.sh --sources /path/to/data --rime /usr/share/rime-data
```

For an explicit source, pass `--sources` to either script with the directory
containing [unicode-math-table.tex](https://github.com/latex3/unicode-math/blob/master/unicode-math-table.tex).
The generator pins the SHA-256 digest and command count for version 0.8r.
Review upstream changes before updating these values.

The generator reclassifies all 2797 names against the main dictionary
using the two checked-in tables, including the commented duplicates.
To rebuild from Unicode 17.0, place [MathClassEx.txt](https://www.unicode.org/Public/math/latest/MathClassEx.txt)
and [UnicodeData.txt](https://www.unicode.org/Public/17.0.0/ucd/UnicodeData.txt)
in one folder and run `python3 .scripts/generate.py --unicode-data /path/to/data`.
The script checks the normalized mappings against a pinned digest.
See [LICENSE-UNICODE](LICENSE-UNICODE) for Unicode data terms.

## Credits

The command mappings derive from [unicode-math](https://ctan.org/pkg/unicode-math)
by Will Robertson, Philipp Stephani, Joseph Wright and Khaled Hosny
([LPPL 1.3c or later](https://www.latex-project.org/lppl/)).

The latex math symbols table sources:

<https://github.com/hubutui/fcitx-table-unicode-latex>
<https://github.com/moebiuscurve/ibus-table-others/blob/master/tables/latex.txt>

## HELP WANTED

* Check if all Unicode math symbols are included.
  + Complete Latex Symbols: <http://tug.ctan.org/info/symbols/comprehensive/symbols-a4.pdf>
  + Unicode <https://en.wikipedia.org/wiki/Mathematical_operators_and_symbols_in_Unicode>

+ Fuzzy match how??
