from odoo import models, fields, api

class MudoVehicle(models.Model):
    _name = 'mudo.vehicle'
    _description = 'TransitOps Vehicle'

    name = fields.Char(string='Vehicle Name/Model', required=True)
    registration_number = fields.Char(string='Registration Number', required=True)
    vehicle_type = fields.Selection([
        ('truck', 'Truck'),
        ('van', 'Van'),
        ('car', 'Car')
    ], string='Type', required=True)
    max_capacity = fields.Float(string='Maximum Load Capacity (kg)', required=True)
    odometer = fields.Float(string='Odometer')
    acquisition_cost = fields.Float(string='Acquisition Cost')
    status = fields.Selection([
        ('available', 'Available'),
        ('on_trip', 'On Trip'),
        ('in_shop', 'In Shop'),
        ('retired', 'Retired')
    ], string='Status', default='available')
    
    _sql_constraints = [
        ('registration_unique', 
         'UNIQUE(registration_number)', 
         'The vehicle registration number must be unique!')
    ]
