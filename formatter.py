import json
import xmltodict


class Formatter:
    @staticmethod
    def to_json(data):
        return json.dumps(data, indent=4, ensure_ascii=False, default=str)

    @staticmethod
    def to_xml(data):
        return xmltodict.unparse({"result": data}, pretty=True)
