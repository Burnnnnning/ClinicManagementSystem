from datetime import timedelta

from flask.json.provider import DefaultJSONProvider


class SQLAJSONProvider(DefaultJSONProvider):
    @staticmethod
    def default(obj):
        if isinstance(obj, timedelta):
            return str(obj)
        return DefaultJSONProvider.default(obj)
