"""Zoom lens, 5 elements, 6.1 to 17.5 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (16.006, 3.0, 1.255497),
    2: (7.538, 5.747, 1.255917),
    3: (1.0, 11.784, 1.254969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -9.523e-05, 4.5464e-06, 1.6971e-07, 1.3904e-09, 1.0324e-11),
    4: (0.0, -0.00056546, -6.9129e-06, -2.5933e-09, -5.4702e-09, -1.9302e-11),
    8: (0.0, 0.004297, 0.00029909, 8.568e-06, 7.6361e-09, 9.0722e-11),
    9: (0.0, 0.0047258, 0.00034027, 1.5656e-05, 1.2088e-08, 9.2646e-11),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (33.297, 0.6, 1.61293),  # 1
        (4.725, 1.9, None),
        (15.092, 1.9, 1.84666),
        (39.019, d4, None),
        (INF, 0.8, None),  # 5
        (4.532, 2.6, 1.618),
        (182.262, 1.5, None),
        (-4.478, 1.0, 1.84666),
        (-6.737, d9, None),
        (INF, 4.3, 1.5168),  # 10
        (INF, 2.8, None),
        (INF, 1.2, 1.58913),
        (-14.546, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5872660A/embodiment-2")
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
