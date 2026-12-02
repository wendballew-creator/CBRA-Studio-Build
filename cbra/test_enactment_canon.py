import os
import tempfile
import unittest
from unittest import mock

from cbra.enactment.material import Corpus, default_corpus_dir

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CANON = os.path.join(REPO, "canon")


class CurrentCanon(unittest.TestCase):
    """The committed canon/ directory is read as Corpus Index v5 lists it."""

    def test_index_v5_is_active(self):
        described = Corpus(CANON).describe()
        self.assertEqual(described["index"], "CBRA_Corpus_Index_v5.md")
        self.assertEqual(described["files"], [
            "CBRA_Kernel_v13.md",
            "CBRA_Reconfiguration_Grammar_v3.md",
            "CBRA_Glossary_v7.md",
            "CBRA_Incompatibility_Constraints_v3.md",
            "CBRA_Metamorphic_Probes_v3.md",
        ])
        self.assertEqual(described["sections"], 199)
        self.assertEqual(described["terms"], 54)


class DefaultCorpusDir(unittest.TestCase):
    def _in(self, names, env=None):
        with tempfile.TemporaryDirectory() as tmp:
            for name in names:
                os.mkdir(os.path.join(tmp, name))
            cwd = os.getcwd()
            os.chdir(tmp)
            try:
                with mock.patch.dict(os.environ, {"CBRA_CORPUS_DIR": env} if env else {}, clear=False):
                    if not env:
                        os.environ.pop("CBRA_CORPUS_DIR", None)
                    return default_corpus_dir()
            finally:
                os.chdir(cwd)

    def test_environment_wins(self):
        self.assertEqual(self._in(["canon", "corpus"], env="/somewhere"), "/somewhere")

    def test_canon_before_corpus(self):
        self.assertEqual(self._in(["canon", "corpus"]), "canon")

    def test_corpus_when_no_canon(self):
        self.assertEqual(self._in(["corpus"]), "corpus")

    def test_none_when_neither(self):
        self.assertIsNone(self._in([]))


if __name__ == "__main__":
    unittest.main()
