"""Zoom lens, 7 elements, 5.1 to 24.44 mm, f/3.5 to 7.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d12, d14
    1: (11.3, 0.98, 3.88),
    2: (6.32, 15.64, 1.55),
    3: (0.35, 33.32, 0.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00124966, -1.80834e-05, 1.65562e-07),
    2: (0.054, 0.000276695, 1.23601e-05, -3.91111e-07),
    5: (0.0, -0.000177183, 5.78325e-06, 2.4614e-07),
    6: (0.0, -9.94457e-05, -7.16642e-09, 4.66973e-07),
    8: (0.0, -0.000495489, -7.16103e-06, 0.0),
    9: (0.0, 0.000226216, 0.0, 0.0),
    14: (0.0, 0.000684926, -1.51451e-06, 0.0),
    15: (0.0, -0.000741285, 1.80025e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-9.089, 0.97, 1.57099),  # 1
        (10.418, 1.79, None),
        (INF, 7.0, 1.883),
        (INF, 0.3, None),
        (27.738, 1.65, 1.80486),  # 5
        (-245.969, d6, None),
        (INF, 0.7, None),
        (6.094, 2.35, 1.4971),
        (-19.599, 0.11, None),
        (11.31, 3.49, 1.76182),  # 10
        (27.648, 0.4, 1.84666),
        (4.463, d12, None),
        (12.547, 2.84, 1.4971),
        (-9.246, d14, None),
        (-20.0, 0.61, 1.5311),  # 15
        (-20.0, 0.35, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8587876B2/example-10")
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
