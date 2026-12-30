"""Lithography lens for 248 nm, NA 0.6, embodiment 2. Optiland 0.7.1.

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
DISTANCE = 92.0  # of the object

ROWS = [  # radius, thickness, index
    (2493.23732, 25.0, 1.50839),  # 1
    (-236.58134, 10.0, None),
    (-148.11147, 15.0, 1.50839),
    (-148.34915, 0.1, None),
    (119.90171, 35.0, 1.50839),  # 5
    (1824.15576, 0.1, None),
    (274.63898, 15.0, 1.50839),
    (106.93904, 13.726, None),
    (671.60093, 11.0, 1.50839),
    (110.28695, 25.0, None),  # 10
    (-125.90464, 11.0, 1.50839),
    (172.41263, 64.79, None),
    (-1143.55993, 23.0, 1.50839),
    (-307.74033, 0.1, None),
    (-8562.31817, 30.0, 1.50839),  # 15
    (-290.74206, 0.1, None),
    (1020.26237, 45.0, 1.50839),
    (-255.59916, 0.1, None),
    (171.99888, 45.0, 1.50839),
    (-14811.05009, 0.1, None),  # 20
    (193.20293, 15.0, 1.50839),
    (118.39968, 34.814, None),
    (-818.52074, 15.0, 1.50839),
    (6209.5973, 9.3, None),
    (-335.94897, 11.0, 1.50839),  # 25
    (140.10037, 40.0, None),
    (-153.76519, 11.0, 1.50839),
    (1508.1673, 9.572, None),
    (-482.58926, 20.0, 1.50839),
    (-251.12791, 0.1, None),  # 30
    (-3776.08034, 23.0, 1.50839),
    (-458.90305, 0.1, None),
    (707.19806, 40.0, 1.50839),
    (-249.98389, 0.1, None),
    (196.24303, 50.0, 1.50839),  # 35
    (-761.51138, 0.1, None),
    (228.86296, 15.0, 1.50839),
    (159.74733, 0.1, None),
    (145.33393, 20.0, 1.50839),
    (141.86524, 35.0, None),  # 40
    (-271.75071, 11.0, 1.50839),
    (155.67524, 20.0, None),
    (-744.49686, 15.0, 1.50839),
    (-729.49976, 14.697, None),
    (-153.0535, 11.0, 1.50839),  # 45
    (-47484.19937, 5.0, None),
    (INF, 7.0, None),
    (-897.96322, 23.906, 1.50839),
    (-210.31265, 0.1, None),
    (701.37353, 35.0, 1.50839),  # 50
    (-310.76514, 0.1, None),
    (262.98965, 35.0, 1.50839),
    (-1180.57855, 0.1, None),
    (181.3987, 40.0, 1.50839),
    (1390.24765, 0.1, None),  # 55
    (154.33848, 26.84, 1.50839),
    (456.12487, 12.73, None),
    (-494.82949, 44.682, 1.50839),
    (-455.26201, 0.1, None),
    (692.73137, 66.877, 1.50839),  # 60
    (1914.75411, 20.467, None),  # 61
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956182A/table-3")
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
