"""Deploy the mixin in Luna Pinyin and check the compiled host configuration."""
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SHARED = Path(os.environ.get("RIME_DATA_DIR", "/usr/share/rime-data")).resolve()


def deploy(work, preset, extras):
    for name in ("latex.schema.yaml", "latex.dict.yaml", "latex.mixin.yaml"):
        shutil.copyfile(ROOT / name, work / name)
    for extra in extras:
        # Keep the optional presets testable without downloading the Unicode tables.
        schema = f"latex_{extra}"
        dictionary = f"latex.{extra}"
        (work / f"{schema}.schema.yaml").write_text(
            f'schema: {{schema_id: {schema}, name: {schema}, version: "1"}}\n'
            f"translator: {{dictionary: {dictionary}}}\n", encoding="utf-8")
        rows = ("⚅\t\\dieface6\n→\t\\rightwardsarrow\nλ\t\\greeksmallletterlamda\n"
                if extra == "unicode_names" else "☉\t\\sun\n~\t\\tilde\n˘\t\\breve\n")
        (work / f"{dictionary}.dict.yaml").write_text(
            f'---\nname: {dictionary}\nversion: "1"\nsort: original\n...\n{rows}', encoding="utf-8")

    (work / "default.custom.yaml").write_text(
        "patch:\n  schema_list: [{schema: luna_pinyin}]\n", encoding="utf-8")
    (work / "luna_pinyin.custom.yaml").write_text(
        f"patch:\n  __include: latex.mixin:/{preset}\n  translator/spelling_hints: 7\n...\n",
        encoding="utf-8")
    build = work / "build"
    build.mkdir()
    subprocess.run(["rime_deployer", "--build", work, SHARED, build], cwd=work, check=True)
    return yaml.safe_load((build / "luna_pinyin.schema.yaml").read_text(encoding="utf-8"))


def commands():
    body = (ROOT / "latex.dict.yaml").read_text(encoding="utf-8").split("\n...\n")[1]
    for line in body.splitlines():
        if line and (not line.startswith("#") or line.startswith("#\t\\")):
            yield line.split("\t")[1]


class MixinTest(unittest.TestCase):
    def test_presets(self):
        for preset, extras in [
            ("patch", []),
            ("with_unicode_names", ["unicode_names"]),
            ("with_all", ["unicode_names", "unicode_names_conflicts"]),
        ]:
            with self.subTest(preset=preset), tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp)
                config = deploy(work, preset, extras)
                self.assertEqual(config["translator"]["spelling_hints"], 7)
                self.assertNotIn("\\", config["speller"]["alphabet"])
                switches = [s.get("name") for s in config["switches"]]
                self.assertLessEqual(switches.count("ascii_punct"), 1)
                self.assertIn("stroke", config["schema"]["dependencies"])
                translators = config["engine"]["translators"]
                self.assertIn("script_translator", translators)
                expected = ["latex_input"] + ["latex_" + name for name in extras]
                self.assertEqual([x for x in translators if x.startswith("table_translator@latex_")],
                                 ["table_translator@" + name for name in expected])
                for name in expected:
                    self.assertEqual(config[name]["tag"], "latex_input")
                    table = config[name]["dictionary"]
                    self.assertEqual(table, "latex" if name == "latex_input" else name.replace("_", ".", 1))
                    self.assertTrue((work / "build" / f"{table}.table.bin").exists(), table)

                pattern = re.compile(config["recognizer"]["patterns"]["latex_input"])
                for code in commands():
                    for end in range(1, len(code) + 1):
                        self.assertIsNotNone(pattern.fullmatch(code[:end]), code)
                self.assertIsNotNone(pattern.search(r"ni\lambda"))
                self.assertIsNone(pattern.search(r"\to1"))
                for code in (r"\dieface6", r"\variationselector1"):
                    self.assertEqual(bool(pattern.fullmatch(code)), bool(extras))


if __name__ == "__main__":
    unittest.main()
