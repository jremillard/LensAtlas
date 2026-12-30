"""Lithography lens for 248 nm, NA 0.75, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 43
EPD = 1.0  # no value depends on it
DISTANCE = 53.511517  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -5.28194e-08, -1.94253e-12, -3.35061e-17, 1.30681e-21),
    32: (0.0, 2.83261e-08, -2.83101e-12, -3.34419e-17, 4.69334e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (424.57965, 14.0, 1.50839),  # 1
    (276.57711, 3.070692, None),
    (376.88702, 22.426998, 1.50839),
    (-388.71851, 0.50111, None),
    (295.50751, 27.657694, 1.50839),  # 5
    (-254.24538, 0.5, None),
    (358.54914, 14.0, 1.50839),
    (195.82711, 12.647245, None),
    (-639.41262, 13.0, 1.50839),
    (150.39696, 24.664558, None),  # 10
    (-144.69206, 13.5, 1.50839),
    (322.10513, 28.955373, None),
    (-109.83313, 16.0, 1.50839),
    (-207.929, 15.959652, None),
    (-160.80348, 26.0, 1.50839),  # 15
    (-141.44401, 5.067636, None),
    (-1685.98156, 41.213135, 1.50839),
    (-211.20833, 0.774762, None),
    (2440.61849, 33.0, 1.50839),
    (-448.06815, 0.5, None),  # 20
    (564.27683, 33.0, 1.50839),
    (5923.72721, 0.5, None),
    (243.35532, 44.114198, 1.50839),
    (-21708.35359, 3.0, None),
    (153.14351, 40.732633, 1.50839),  # 25
    (319.8599, 3.0, None),
    (339.65899, 19.0, 1.50839),
    (157.46424, 18.907281, None),
    (743.92557, 16.0, 1.50839),
    (112.50731, 38.722843, None),  # 30
    (-161.32909, 14.0, 1.50839),
    (281.95994, 26.642118, None),
    (-160.27838, 17.0, 1.50839),
    (449.56755, 10.306295, None),
    (1951.49846, 19.0, 1.50839),  # 35
    (877.78564, 6.606143, None),
    (-9151.8755, 29.645235, 1.50839),
    (-299.45605, 0.532018, None),
    (3339.76762, 35.747859, 1.50839),
    (-299.74075, 0.646375, None),  # 40
    (822.44376, 33.0, 1.50839),
    (-550.76603, 2.970732, None),
    (INF, 16.774949, None),
    (562.40254, 31.717853, 1.50839),
    (-1626.95189, 71.859285, None),  # 45
    (481.08843, 33.425832, 1.50839),
    (-1672.85856, 0.5, None),
    (188.39765, 49.237219, 1.50839),
    (3293.78061, 0.5, None),
    (158.00533, 35.070956, 1.50839),  # 50
    (502.57007, 11.179008, None),
    (-1621.68742, 18.0, 1.50839),
    (226.39742, 2.757724, None),
    (122.08486, 43.603688, 1.50839),
    (278.54937, 2.018765, None),  # 55
    (350.99846, 39.566779, 1.50839),
    (5458.39044, 12.000001, None),  # 57
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6538821B2/embodiment-1")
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
