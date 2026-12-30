"""Zoom lens, 7 elements, 3 to 9 mm, f/2.8 to 5.3. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d12, d14, d16
    1: (7.91, 0.24, 2.12, 1.01, 0.72689),
    2: (3.24, 2.88, 2.25, 1.07, 0.727919),
    3: (0.91, 6.07, 4.11, 0.18, 0.724712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.565, -0.000129926, 0.00010559, -7.93901e-06, 2.72375e-07),
    6: (-0.137, -0.00131726, -0.000141891, 6.88204e-05, -1.74013e-05),
    8: (-1.367, -0.00160327, -0.000135433, 0.0, 0.0),
    12: (0.0, 0.0017253, 2.23148e-05, 0.0, 0.0),
    14: (-14.842, -0.000174997, 2.64295e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-235.855, 0.6, 1.6935),  # 1
        (3.549, 1.59, None),
        (6.625, 0.91, 1.84666),
        (12.436, d4, None),
        (INF, 0.1, None),  # 5
        (3.797, 1.06, 1.6935),
        (-17.794, 0.1, None),
        (7.931, 0.78, 1.788),
        (-4.713, 0.6, 1.68893),
        (2.574, d10, None),  # 10
        (4.259, 0.66, 1.497),
        (6.233, d12, None),
        (INF, 0.79, 1.7432),
        (-8.029, d14, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7540671B2/example-6")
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
