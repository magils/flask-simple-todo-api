from marshmallow import Schema, fields


class HealthCheck(Schema):
    status = fields.Str(required=True)
    description = fields.Str(required=True)
    date = fields.DateTime()