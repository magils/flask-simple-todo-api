from marshmallow import Schema, fields

class StatusResponse(Schema):
    status = fields.Str(required=True)
    description = fields.Str(required=True)
    date = fields.DateTime(required=True)