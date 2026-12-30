"""Miniature camera lens, 7 elements, 1.04 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-50.0, 0.03249369, -0.01263553, 0.001981376, -0.0001663552, 7.43026e-06, -1.381872e-07),
    4: (-0.904473, 0.05997618, -0.01795088, -0.009265896, 0.00514145, -0.0008874027, 5.267881e-05),
    5: (-7.090288, -0.009977766, 0.001316325, 0.0, 0.0, 0.0, 0.0),
    6: (-2.256187, 0.002827595, -0.0002297607, 0.0, 0.0, 0.0, 0.0),
    8: (-6.622161, -0.0223752, -0.3224951, 0.720616, -1.776174, 0.0, 0.0),
    9: (1.555284, -0.290745, 0.7435095, -1.124138, 0.5715935, 0.0, 0.0),
    10: (-1.822471, -0.300284, 1.236175, -2.125112, 1.313629, 0.0, 0.0),
    11: (98.782576, -0.08402233, 0.4097405, -0.463609, 0.2164448, -0.04176504, 0.0),
    12: (-4.605857, -0.04677306, -1.409829e-05, 0.0456558, -0.02528014, 0.003828829, 0.0),
    13: (-49.920795, -0.2487804, 0.3420216, -0.3816275, 0.2506305, -0.05483105, 0.0),
    14: (-10.0, -0.185019, -0.1701399, 0.1842324, -0.04289218, -0.0003574786, 0.0001470332),
    15: (-2.214673, -0.2782233, 0.1267887, -0.03885883, 0.008565027, -0.0008996769, -4.635731e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.335, 1.0, 1.72916),  # 1
    (2.991, 1.8, None),
    (73.552, 0.89, 1.5441),
    (1.838, 1.19, None),
    (13.946, 1.1, 1.82943),  # 5
    (-3.873, 0.59, None),
    (INF, 0.04, None),
    (2.825, 0.79, 1.5441),
    (-1.458, 0.11, None),
    (-1.444, 0.4, 1.651),  # 10
    (10.455, 0.05, None),
    (2.316, 0.77, 1.5441),
    (-3.51, 0.19, None),
    (1.564, 0.45, 1.651),
    (1.18, 0.47, None),  # 15
    (INF, 0.11, 1.5168),
    (INF, 0.35, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11092787B2/table-9")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
