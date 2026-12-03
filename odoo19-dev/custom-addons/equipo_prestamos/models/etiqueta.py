# models/Etiqueta.py
from odoo import fields, models


class Etiqueta(models.Model):
    _name = 'equipo.prestamos.etiqueta'
    _description = 'Etiqueta de Equipos'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Etiqueta')
    descripcion = fields.Char(string='Descripción')
    