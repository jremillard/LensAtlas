"""Zoom lens, embodiment 13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7
    1: (16.116, 10.87006),
    2: (12.426, 20.91502),
    3: (8.0, 43.84014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.00034523, 3.5969e-06, -1.8748e-07, 4.1923e-10, 7.7293e-11, -1.254e-12),
    2: (0.0, -0.00031344, 3.4395e-07, 3.6539e-08, -4.6741e-10, -1.0495e-10, 0.0),
    6: (0.0, 0.00042752, -9.7585e-06, 1.3792e-07, 7.6947e-10, -3.7263e-11, 2.6329e-13),
    7: (0.0, 0.00022755, -3.7558e-06, 2.8305e-08, 1.2918e-10, -3.3933e-12, 1.4544e-14),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (15.284, 2.531, 1.84666),  # 1
        (10.517, 4.5, None),
        (52.41, 3.41, 1.48749),
        (-10.018, 1.533, None),
        (INF, d5, None),  # 5
        (-10.304, 0.8, 1.51178),
        (-54.368, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815324A/embodiment-13")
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
