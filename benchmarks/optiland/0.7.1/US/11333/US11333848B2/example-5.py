"""Miniature camera lens, 4 elements, 3.63 mm, f/2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.1693, 0.044115, 0.041657, -0.1217, 0.17749, -0.15405, -0.0062958),
    3: (43.398, 0.017719, -0.17849, -0.59335, 1.3164, -0.77884, -0.028923),
    4: (46.706, 0.2127, -0.28652, -0.28856, 0.99807, -0.54015, 0.058024),
    5: (30.835, 0.23418, -0.113, -0.087197, 0.75765, -1.1758, 0.85685),
    6: (-14.87, -0.13542, -0.18851, 1.0021, -2.5217, 2.9616, -1.4795),
    7: (-4.09, -0.15909, 0.13815, -0.10093, 0.053274, 0.053274, 0.00094498),
    8: (-25.31, -0.13073, 0.05446, -0.0046702, -0.0013652, 0.00032079, -1.9705e-05),
    9: (-12.523, -0.072358, 0.021624, -0.0043734, 0.00034039, 1.6803e-05, -2.8508e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.231, None),  # 1
    (1.369, 0.742, 1.54),
    (52.594, 0.073, None),
    (-6.13, 0.25, 1.66),
    (26.675, 0.463, None),  # 5
    (-2.539, 1.009, 1.54),
    (-1.056, 0.376, None),
    (-2.886, 0.363, 1.54),
    (1.89, 0.174, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.634, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11333848B2/example-5")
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
