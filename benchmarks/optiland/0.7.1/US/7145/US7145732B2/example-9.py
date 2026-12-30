"""Zoom lens, 5 elements, 4 to 11.4 mm, f/2.7 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (10.51, 1.502, 0.8911509),
    2: (3.153, 5.636, 0.8580726),
    3: (0.8, 9.396, 0.8348872),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000606, -4.34e-06, -3.11e-08, 3.14e-09),
    2: (0.0, -0.000303, 1.46e-05, -2.13e-07, -5.75e-08),
    6: (0.0, 0.0075, -0.000109, -0.000161, 2.02e-05),
    7: (0.0, 0.0324, -0.0036, 2.38e-05, 6.98e-05),
    8: (0.0, 0.0275, -0.000286, -0.000223, 0.000201),
    10: (0.0, 0.00158, -5.13e-05, 2.62e-05, -8.92e-07),
    11: (0.0, 0.00453, -0.000369, 5.14e-05, 2.46e-06),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-26.846, 0.8, 1.53048),  # 1
        (4.476, 1.293, None),
        (6.361, 1.815, 1.5834),
        (12.521, d4, None),
        (2.777, 1.519, 1.53048),  # 5
        (-5.287, 0.5, None),
        (-2.707, 0.996, 1.5834),
        (652.864, 0.0, None),
        (INF, d9, None),
        (7.766, 2.67, 1.53048),  # 10
        (-130.729, 1.571, None),
        (INF, 1.0, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7145732B2/example-9")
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
