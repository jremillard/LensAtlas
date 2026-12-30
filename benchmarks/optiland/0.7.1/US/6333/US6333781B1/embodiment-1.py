"""Lithography lens for 248 nm, NA 0.65, 1/5, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 42
EPD = 1.0  # no value depends on it
DISTANCE = 95.789  # of the object

ROWS = [  # radius, thickness, index
    (INF, 20.0, 1.50839),  # 1
    (336.17, 15.668, None),
    (563.367, 34.0, 1.50839),
    (-332.714, 1.0, None),
    (249.094, 27.524, 1.50839),  # 5
    (1176.506, 1.0, None),
    (240.828, 30.25, 1.50839),
    (INF, 1.0, None),
    (244.881, 31.413, 1.50839),
    (110.226, 25.492, None),  # 10
    (644.121, 21.7, 1.50839),
    (-328.953, 1.0, None),
    (INF, 13.65, 1.50839),
    (131.044, 31.274, None),
    (-213.28, 12.5, 1.50839),  # 15
    (218.736, 26.0, None),
    (-136.472, 14.0, 1.50839),
    (INF, 31.419, None),
    (INF, 36.7, 1.50839),
    (-173.675, 12.082, None),  # 20
    (-132.991, 31.308, 1.50839),
    (-192.471, 1.0, None),
    (-765.118, 26.256, 1.50839),
    (-285.268, 1.0, None),
    (2894.323, 26.25, 1.50839),  # 25
    (-526.328, 1.0, None),
    (507.49, 27.709, 1.50839),
    (-1947.222, 1.0, None),
    (240.851, 33.368, 1.50839),
    (1110.453, 1.0, None),  # 30
    (192.088, 35.174, 1.50839),
    (137.138, 9.45, None),
    (173.194, 17.6, 1.50839),
    (129.182, 38.413, None),
    (-281.451, 13.5, 1.50839),  # 35
    (235.46, 33.518, None),
    (-163.802, 34.0, 1.50839),
    (-1790.552, 24.038, None),
    (INF, 9.411, None),
    (-449.437, 22.117, 1.50839),  # 40
    (-234.289, 3.0, None),
    (INF, 10.0, None),
    (1108.176, 29.2, 1.50839),
    (-443.806, 1.0, None),
    (528.77, 38.0, 1.50839),  # 45
    (-505.654, 18.01, None),
    (-257.696, 24.75, 1.50839),
    (-304.843, 1.0, None),
    (442.554, 31.05, 1.50839),
    (-3008.588, 1.0, None),  # 50
    (231.883, 29.4, 1.50839),
    (520.812, 1.0, None),
    (173.241, 29.75, 1.50839),
    (304.512, 1.0, None),
    (135.803, 36.0, 1.50839),  # 55
    (367.207, 4.609, None),
    (555.265, 20.0, 1.50839),
    (80.149, 24.952, None),
    (91.12, 57.685, 1.50839),
    (621.786, 18.023, None),  # 60
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333781B1/embodiment-1")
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
