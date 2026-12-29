# Documentación Técnica — CORBD

## 1. Formato de persistencia JSON

La base de datos se almacena como un objeto raíz donde cada clave es el nombre de un diccionario y su valor es un mapeo `dato -> correlativo`:

```json
{
  "general": {},
  "enero": {
    "REG-001": 1,
    "REG-002": 2
  }
}
