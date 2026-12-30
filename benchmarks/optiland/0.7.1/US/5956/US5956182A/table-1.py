"""Lithography lens for 248 nm, NA 0.6, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 47
EPD = 1.0  # no value depends on it
DISTANCE = 105.268  # of the object

ROWS = [  # radius, thickness, index
    (-669.68334, 20.0, 1.50839),  # 1
    (-309.99459, 0.1, None),
    (210.29663, 27.886, 1.50839),
    (-516.37585, 0.1, None),
    (270.30754, 19.249, 1.50839),  # 5
    (-7567.33941, 0.1, None),
    (182.90544, 11.0, 1.50839),
    (104.85643, 20.5, None),
    (-264.44547, 11.0, 1.50839),
    (172.70392, 16.0, None),  # 10
    (-249.30625, 11.0, 1.50839),
    (235.21985, 35.766, None),
    (-111.29536, 23.005, 1.50839),
    (-133.3239, 0.1, None),
    (-460.00737, 30.0, 1.50839),  # 15
    (-223.26007, 0.1, None),
    (1915.62813, 30.0, 1.50839),
    (-211.7531, 0.1, None),
    (161.95905, 40.0, 1.50839),
    (-3974.64491, 22.406, None),  # 20
    (-745.39682, 10.0, 1.50839),
    (-9743.67518, 26.532, None),
    (268.27626, 11.0, 1.50839),
    (114.96474, 27.0, None),
    (-228.25526, 11.0, 1.50839),  # 25
    (167.51021, 34.0, None),
    (-130.0, 11.0, 1.50839),
    (-1300.88357, 7.742, None),
    (-311.67129, 25.0, 1.50839),
    (-190.88633, 0.1, None),  # 30
    (2674.55282, 37.0, 1.50839),
    (-228.59122, 0.1, None),
    (1317.72265, 35.0, 1.50839),
    (-317.6071, 0.1, None),
    (193.21354, 50.0, 1.50839),  # 35
    (-1045.7382, 0.1, None),
    (165.16413, 24.0, 1.50839),
    (308.29209, 7.565, None),
    (856.28379, 11.0, 1.50839),
    (130.379, 35.0, None),  # 40
    (-249.45861, 11.0, 1.50839),
    (175.52447, 32.0, None),
    (-144.77608, 11.0, 1.50839),
    (-740.78121, 3.986, None),
    (INF, 5.0, 1.50839),  # 45
    (INF, 3.986, None),
    (INF, 5.986, None),
    (-613.66107, 25.598, 1.50839),
    (-187.6513, 0.1, None),
    (602.78505, 35.0, 1.50839),  # 50
    (-295.5474, 0.1, None),
    (213.08484, 35.0, 1.50839),
    (-2955.27523, 0.1, None),
    (173.99718, 33.578, 1.50839),
    (1169.89682, 0.1, None),  # 55
    (151.76291, 32.183, 1.50839),
    (296.12642, 10.384, None),
    (-963.67753, 26.4, 1.50839),
    (1673.62416, 1.909, None),
    (787.0441, 63.396, 1.50839),  # 60
    (-773.033, 20.467, None),  # 61
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956182A/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
