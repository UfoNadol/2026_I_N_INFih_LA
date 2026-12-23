import json
import unittest
import xml.etree.ElementTree as ET

from hello_world.formater import PLAIN, PLAIN_LO, PLAIN_UP, JSON, XML
from hello_world.formater import get_formatted

MSG = "Hello World!"
IMIE = "Michał"


class TestFormater(unittest.TestCase):
    def test_plain(self):
        self.assertEqual("Michał Hello World!",
                         get_formatted(MSG, IMIE, PLAIN))

    def test_plain_uppercase(self):
        self.assertEqual("MICHAŁ HELLO WORLD!",
                         get_formatted(MSG, IMIE, PLAIN_UP))

    def test_plain_lowercase(self):
        self.assertEqual("michał hello world!",
                         get_formatted(MSG, IMIE, PLAIN_LO))

    def test_json(self):
        r = json.loads(get_formatted(MSG, IMIE, JSON))
        self.assertEqual({"imie": IMIE, "msg": MSG}, r)

    def test_json_special_characters(self):
        r = json.loads(get_formatted('a "b" c', IMIE, JSON))
        self.assertEqual('a "b" c', r["msg"])

    def test_xml(self):
        root = ET.fromstring(get_formatted(MSG, IMIE, XML))
        self.assertEqual("greetings", root.tag)
        self.assertEqual(IMIE, root.find("name").text)
        self.assertEqual(MSG, root.find("msg").text)

    def test_xml_special_characters(self):
        root = ET.fromstring(get_formatted("a < b & c", IMIE, XML))
        self.assertEqual("a < b & c", root.find("msg").text)

    def test_unknown_format(self):
        self.assertEqual("", get_formatted(MSG, IMIE, "nieznany"))
