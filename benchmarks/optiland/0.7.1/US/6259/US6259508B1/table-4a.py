"""Lithography lens for 248 nm, NA 0.8, working example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 42
EPD = 1.0  # no value depends on it
DISTANCE = 56.195  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    28: (0.0, -1.297e-09, -2.23515e-14, 2.71217e-19, 4.78605e-24, 0.0, 0.0),
    33: (1.140743, -1.17013e-08, 2.95847e-12, 7.22796e-17, 3.50053e-21, -4.73158e-25, 1.77468e-29),
    37: (-0.511241, -2.90908e-09, -3.82923e-13, 9.51818e-19, -1.02058e-21, 7.38868e-26, -3.11809e-30),
    54: (0.0, 6.88715e-09, 8.36584e-13, -4.26325e-17, 9.02955e-22, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-281.019, 13.0, 1.50839),  # 1
    (316.929, 8.609, None),
    (2500.0, 26.225, 1.50839),
    (-303.36, 1.0, None),
    (804.062, 24.227, 1.50839),  # 5
    (-318.842, 1.0, None),
    (354.459, 29.152, 1.50839),
    (-377.293, 1.0, None),
    (263.543, 17.0, 1.50839),
    (199.659, 6.604, None),  # 10
    (295.344, 30.241, 1.50839),
    (-307.153, 1.074, None),
    (-2000.0, 13.052, 1.50839),
    (152.095, 25.535, None),
    (-226.948, 12.0, 1.50839),  # 15
    (199.97, 23.919, None),
    (-200.43, 12.5, 1.50839),
    (750.0, 29.58, None),
    (-134.929, 18.0, 1.50839),
    (-423.324, 6.957, None),  # 20
    (-286.676, 29.399, 1.50839),
    (-167.682, 1.0, None),
    (INF, 40.813, 1.50839),
    (-266.938, 1.0, None),
    (3220.051, 42.89, 1.50839),  # 25
    (-317.569, 1.0, None),
    (302.026, 48.17, 1.50839),
    (-1518.815, 1.0, None),
    (171.737, 46.214, 1.50839),
    (481.358, 20.022, None),  # 30
    (458.364, 20.729, 1.50839),
    (121.84, 46.884, None),
    (-203.076, 12.0, 1.50839),
    (185.0, 45.147, None),
    (-121.196, 12.85, 1.50839),  # 35
    (INF, 11.728, None),
    (-465.519, 39.959, 1.50839),
    (-170.031, 4.118, None),
    (INF, 8.882, None),
    (663.26, 40.673, 1.50839),  # 40
    (-392.224, 0.0, None),
    (INF, 9.244, None),
    (1492.727, 49.719, 1.50839),
    (-277.593, 12.757, None),
    (-214.522, 27.25, 1.50839),  # 45
    (-282.481, 10.0, None),
    (261.717, 41.243, 1.50839),
    (1246.12, 1.0, None),
    (188.0, 39.612, 1.50839),
    (439.103, 1.0, None),  # 50
    (178.0, 29.125, 1.50839),
    (307.599, 1.0, None),
    (147.699, 33.313, 1.50839),
    (461.089, 4.088, None),
    (612.505, 24.5, 1.50839),  # 55
    (65.463, 6.105, None),
    (66.0, 60.0, 1.50839),
    (373.143, 8.547, None),  # 58
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6259508B1/table-4a")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
