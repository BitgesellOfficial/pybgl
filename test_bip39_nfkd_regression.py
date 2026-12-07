"""BIP39 seed derivation regression tests without native crypto dependencies.

The project imports compiled extensions globally. To test the pure-Python
mnemonic_to_seed function on a minimal host, extract its real source AST
and execute only that definition against the Python standard library.
"""
import ast
import hashlib
from pathlib import Path
import unittest
import unicodedata

SOURCE=Path(__file__).resolve().parent/"pybgl"/"functions"/"bip39_mnemonic.py"
TREE=ast.parse(SOURCE.read_text(encoding="utf-8"))
FN=next(n for n in TREE.body if isinstance(n,ast.FunctionDef) and n.name=="mnemonic_to_seed")
SCOPE={"hashlib":hashlib,"unicodedata":unicodedata}
exec(compile(ast.Module(body=[FN],type_ignores=[]),str(SOURCE),"exec"),SCOPE)
mnemonic_to_seed=SCOPE["mnemonic_to_seed"]

PHRASE="abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about"

class BIP39NFKDRegression(unittest.TestCase):
    def test_bip39_known_english_vector(self):
        self.assertTrue(mnemonic_to_seed(PHRASE,"TREZOR").startswith(
            "c55257c360c07c72029aebc1b53c05ed0362ada38ead3e3e9efa3708e5349553"))
    def test_canonically_equivalent_passphrases(self):
        self.assertEqual(mnemonic_to_seed(PHRASE,"café"),
                         mnemonic_to_seed(PHRASE,unicodedata.normalize("NFKD","café")))
    def test_canonically_equivalent_mnemonics(self):
        self.assertEqual(mnemonic_to_seed("café words"),
                         mnemonic_to_seed(unicodedata.normalize("NFKD","café words")))
    def test_bip39_reference_derivation(self):
        phrase="café words";passphrase="Passphrase café"
        expected=hashlib.pbkdf2_hmac("sha512",
            unicodedata.normalize("NFKD",phrase).encode("utf-8"),
            ("mnemonic"+unicodedata.normalize("NFKD",passphrase)).encode("utf-8"),
            2048).hex()
        self.assertEqual(mnemonic_to_seed(phrase,passphrase),expected)
    def test_bytes_return_matches_hex(self):
        self.assertEqual(mnemonic_to_seed(PHRASE,"TREZOR",hex=False).hex(),
                         mnemonic_to_seed(PHRASE,"TREZOR"))

if __name__=="__main__":
    unittest.main()
