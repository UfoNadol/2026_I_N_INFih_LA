import json
import unittest
from hello_world import app
from hello_world.formater import SUPPORTED


class FlaskrTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.app = app.test_client()

    def test_outputs(self):
        rv = self.app.get('/outputs')
        self.assertEqual(', '.join(SUPPORTED), rv.data.decode('utf-8'))

    def test_msg_with_output(self):
        rv = self.app.get('/?output=json')
        self.assertEqual({"imie": "Michał", "msg": "Hello World!"},
                         json.loads(rv.data))

    def test_xml_output(self):
        rv = self.app.get('/?output=xml')
        self.assertEqual("<greetings>\n"
                         "  <name>Michał</name>\n"
                         "  <msg>Hello World!</msg>\n"
                         "</greetings>",
                         rv.data.decode('utf-8'))

    def test_name_from_argument(self):
        rv = self.app.get('/?name=apolonia&output=json')
        self.assertEqual({"imie": "apolonia", "msg": "Hello World!"},
                         json.loads(rv.data))

    def test_default_name(self):
        rv = self.app.get('/')
        self.assertEqual("Michał Hello World!", rv.data.decode('utf-8'))
