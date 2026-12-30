"""Miniature camera lens, 5 elements, 3.398 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.16083, -0.026704, 0.029338, -0.20099, 0.248, -0.20019, 0.0),
    2: (-45.383, 0.011913, -0.013865, -0.055818, -0.2763, 0.46606, 0.0),
    4: (43.205, -0.032452, 0.27084, -0.60181, 0.7088, -0.1758, 0.0),
    5: (-7.6099, 0.15519, 0.1779, -0.44645, 0.64755, 0.0057602, 0.0),
    6: (-765.38, 0.020095, -0.076563, 0.037286, 0.15787, -0.45503, 0.0),
    8: (-167.63, -0.058395, 0.016349, -0.2739, 0.26753, -0.10632, -0.070132),
    9: (12.243, 0.027568, -0.065948, 0.030434, -0.0052851, -0.0058282, 0.0026442),
    10: (-16.82, -0.24472, 0.073622, 0.012465, -0.0073749, 0.00039514, 9.9209e-05),
    11: (-7.4201, -0.14069, 0.052461, -0.018909, 0.0035234, -0.00031095, 2.58e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.317, 0.6339, 1.53156),  # 1
    (-6.0634, 0.0, None),
    (INF, 0.04, None),
    (6.6704, 0.3, 1.634),
    (1.6144, 0.232, None),  # 5
    (9.3977, 0.355, 1.53156),
    (INF, 0.3262, None),
    (-3.3775, 0.4787, 1.634),
    (-5.0958, 0.055, None),
    (1.4755, 0.5261, 1.53156),  # 10
    (1.1182, 0.1657, None),
    (INF, 0.3, 1.62),
    (INF, 0.44, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9465193B2/embodiment-5")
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
