# -*- coding: utf-8 -*-
{
    'name': 'Motsoft Sale Report Extra',
    'summary': 'Añade la dirección de envío al análisis de ventas',
    'description': """
Motsoft Sale Report Extra
=========================

Amplía el informe de ventas (``sale.report``) con campos adicionales
para poder analizar las ventas con más detalle.

Funcionalidades
---------------
* Añade el campo **Dirección de envío** (``partner_shipping_id``) al
  modelo ``sale.report``.
* Permite agrupar por dirección de envío en el buscador del informe
  (Ventas > Informes > Ventas), en las vistas Kanban, Pivot y Gráfico.
* Permite saber a qué delegación o dirección se han enviado los productos
  vendidos.

Uso
---
1. Ir a Ventas > Informes > Ventas.
2. Desplegar el buscador y, en "Agrupar por", elegir "Dirección de envío".    
    """,

    'author': "motsoft",
    'website': "",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Sales',
    'version': '15.0.1.0',

    # any module necessary for this one to work correctly
    'depends': [
        'sale'
    ],
    'data': [
        'views/sale_report_views.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
}
