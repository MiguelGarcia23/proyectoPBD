import json
def lambda_handler
(
event
,
context
):
# Información de los registros del evento
for
record
in
event[
'Records'
]:
# Obtener el tipo de evento (ObjectCreated o ObjectRemoved)
event_name
=
record[
'eventName'
]
bucket_name
=
record[
's3'
][
'bucket'
][
'name'
]
file_key
=
record[
's3'
][
'object'
][
'key'
]
# Generar el mensaje en función del tipo de evento
if
event_name.startswith(
"ObjectCreated"
):
message
=
f
"Archivo agregado:
{
file_key
}
en el bucket
{
bucket_name
}
."
elif
event_name.startswith(
"ObjectRemoved"
):
message
=
f
"Archivo eliminado:
{
file_key
}
en el bucket
{
bucket_name
}
."
else
:
message
=
"Evento desconocido."
# Imprimir el mensaje (puedes reemplazar esto para enviarlo a SNS, CloudWatch, etc.)
print
(message)
return
{
'statusCode'
:
200
,
'body'
: json.dumps(
'Notificación procesada correctamente'
)
}