import unittest

from pybgl.functions.address import (
    address_net_type,
    address_to_hash,
    address_to_script,
    address_type,
    get_witness_version,
)


class bech32_address_decode(unittest.TestCase):
    def test_uppercase_segwit_decode_matches_lowercase(self):
        address = "bgl1qdzjn6rd7e84lt2m5d3yf9jcg42ncdje7vhp4rl"
        uppercase_address = address.upper()

        self.assertEqual(address_to_hash(uppercase_address), address_to_hash(address))
        self.assertEqual(address_to_script(uppercase_address), address_to_script(address))
        self.assertEqual(address_type(uppercase_address), "P2WPKH")
        self.assertEqual(address_net_type(uppercase_address), "mainnet")
        self.assertEqual(get_witness_version(uppercase_address), get_witness_version(address))


if __name__ == "__main__":
    unittest.main()
