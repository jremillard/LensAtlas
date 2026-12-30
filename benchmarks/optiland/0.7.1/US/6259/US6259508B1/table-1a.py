"""Lithography lens for 248 nm, NA 0.8, working example 1. Optiland 0.7.1.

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
DISTANCE = 56.938  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    33: (1.212633, -1.37869e-08, 3.11693e-12, 5.04656e-17, 6.46573e-22, -3.20804e-25, 1.66371e-29),
    37: (-0.419761, -3.03031e-09, -3.82761e-13, 4.92647e-18, -1.27524e-21, 1.11209e-25, -4.75978e-30),
    54: (0.0, 6.78816e-09, 9.68697e-13, -5.23581e-17, 1.18829e-21, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-255.627, 13.0, 1.50839),  # 1
    (306.419, 8.567, None),
    (1565.905, 26.363, 1.50839),
    (-286.322, 1.0, None),
    (828.381, 24.476, 1.50839),  # 5
    (-314.474, 1.0, None),
    (332.392, 29.451, 1.50839),
    (-407.364, 1.0, None),
    (271.626, 17.0, 1.50839),
    (204.642, 6.844, None),  # 10
    (311.458, 31.538, 1.50839),
    (-295.797, 1.0, None),
    (-2000.0, 12.436, 1.50839),
    (152.723, 25.832, None),
    (-224.897, 12.0, 1.50839),  # 15
    (194.016, 23.075, None),
    (-228.159, 12.5, 1.50839),
    (750.0, 29.56, None),
    (-125.249, 18.0, 1.50839),
    (-456.292, 6.197, None),  # 20
    (-316.444, 29.551, 1.50839),
    (-168.563, 1.0, None),
    (INF, 40.572, 1.50839),
    (-267.422, 1.0, None),
    (2178.298, 44.226, 1.50839),  # 25
    (-317.5, 1.0, None),
    (309.182, 47.253, 1.50839),
    (-1355.659, 1.0, None),
    (171.033, 46.299, 1.50839),
    (475.084, 20.092, None),  # 30
    (465.958, 20.807, 1.50839),
    (118.116, 46.763, None),
    (-211.023, 12.0, 1.50839),
    (186.008, 44.783, None),
    (-120.544, 12.85, 1.50839),  # 35
    (INF, 11.955, None),
    (-477.419, 39.938, 1.50839),
    (-169.642, 4.108, None),
    (INF, 8.892, None),
    (684.757, 40.83, 1.50839),  # 40
    (-391.691, 0.0, None),
    (INF, 9.043, None),
    (1500.0, 49.893, 1.50839),
    (-274.486, 12.401, None),
    (-214.316, 27.25, 1.50839),  # 45
    (-282.306, 10.0, None),
    (260.941, 40.402, 1.50839),
    (1227.057, 1.0, None),
    (188.0, 39.918, 1.50839),
    (444.771, 1.0, None),  # 50
    (178.0, 29.205, 1.50839),
    (308.876, 1.0, None),
    (149.162, 33.19, 1.50839),
    (476.624, 3.871, None),
    (613.189, 24.077, 1.50839),  # 55
    (65.511, 6.493, None),
    (66.07, 60.0, 1.50839),
    (367.843, 8.558, None),  # 58
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6259508B1/table-1a")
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
