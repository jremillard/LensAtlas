"""Zoom lens, 13 elements, 16.06 to 27.16 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.8  # no value depends on it

POSITIONS = {  # d6, d8, d18, d21, d25, d26
    1: (13.76, 12.82, 2.5, 2.5, 19.84, 0.003599),
    2: (8.36, 9.46, 3.5, 2.54, 22.15, -0.01633),
    3: (2.2, 2.99, 5.93, 2.83, 25.9, -0.039668),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.448159, -1.86189e-06, -3.09593e-09, 2.81578e-12, -6.23428e-14, 0.0),
    9: (0.0, 4.97165e-05, 1.93393e-07, -2.02695e-10, -1.58137e-12, 1.03728e-15),
    10: (0.0, 6.77292e-05, 2.56429e-07, 1.2621e-10, 0.0, 0.0),
    17: (0.0, -6.98803e-06, -1.25461e-08, 5.61959e-11, 0.0, 0.0),
    18: (0.0, 1.03744e-05, -4.8452e-08, 3.45004e-10, -2.45693e-12, 5.36022e-15),
    24: (0.0, -3.8213e-05, 8.39516e-08, -3.82431e-12, -9.35245e-13, 0.0),
    25: (0.0, -1.31196e-05, 1.00488e-07, 2.2614e-10, -2.54214e-12, 5.85228e-15),
}  # fmt: skip


def rows(d6, d8, d18, d21, d25, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (85.138, 1.6, 1.77173),  # 1
        (13.94, 9.88, None),
        (374.875, 1.3, 1.49845),
        (21.434, 0.3, None),
        (21.236, 3.8, 1.79535),  # 5
        (37.808, d6, None),
        (28.558, 2.27, 1.59666),
        (64.334, d8, None),
        (6872.869, 2.36, 1.77173),
        (2090.499, 1.25, None),  # 10
        (36.544, 3.93, 1.49778),
        (74.916, 4.02, None),
        (INF, 2.0, None),
        (31.292, 1.0, 2.00912),
        (17.403, 6.9, 1.49845),  # 15
        (-46.767, 0.3, None),
        (43.483, 6.4, 1.49856),
        (-21.851, d18, None),
        (-59.152, 3.22, 1.95825),
        (-20.647, 1.0, 1.75453),  # 20
        (20.288, d21, None),
        (23.167, 8.62, 1.4381),
        (-25.475, 2.74, None),
        (-118.914, 1.2, 1.85639),
        (56.026, d25, None),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12782682B2/example-4")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
