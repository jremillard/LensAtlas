"""Miniature camera lens, 6 elements, 2.99 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-20.0089, 0.380108, -0.81496, 0.96601, -0.0625729, -1.37423, 1.00185),
    2: (-1.0, -0.357333, 1.14385, -2.26356, 2.9344, -4.17981, 3.60537),
    3: (44.6964, -0.355427, 1.53453, -2.05244, -2.02999, 1.69353, 8.7471),
    4: (-0.210166, 0.000412796, -0.00270401, -0.0220458, -0.0619677, -0.324046, 0.0),
    6: (-1.02744, -0.00328069, 0.00466075, 0.0447854, 0.165847, 0.284522, 0.0),
    7: (18.096, -0.229681, 0.497632, 0.0714147, -2.23522, 2.68362, 1.47665),
    8: (-20.241, -0.583493, 0.246704, -1.52896, 3.48616, -1.7156, 0.0),
    9: (-0.263343, -0.429299, 0.462472, -0.945293, 1.20174, -0.624587, 0.0),
    10: (-79.4962, -0.415408, 0.933003, -1.28378, 1.20691, -0.560991, 0.0685525),
    11: (-3.05268, -0.348302, 0.392587, -0.442735, 0.521271, -0.191639, 0.0),
    12: (14.9738, -0.133598, 0.0897814, 0.0168387, -0.0601168, 0.0274569, -0.00364822),
    13: (-8.28362, -0.188159, 0.129827, -0.06922, 0.0229845, -0.00454883, 0.000373653),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.678652, 0.466, 1.544),  # 1
    (30.001695, 0.05, None),
    (7.007736, 0.26, 1.634),
    (2.998757, 0.05, None),
    (INF, 0.039, None),  # 5
    (3.506372, 0.318, 1.614),
    (4.95341, 0.208, None),
    (9.955567, 0.26, 1.514),
    (3.072983, 0.153, None),
    (-4.077037, 0.644, 1.544),  # 10
    (-0.620079, 0.107, None),
    (-8.337085, 0.362, 1.544),
    (0.836973, 0.5, None),
    (INF, 0.21, 1.517),
    (INF, 0.475, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8310767B2/embodiment-5")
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
