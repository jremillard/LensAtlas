"""Zoom lens for a digital camera with plastic lenses, 6.3-18 mm, f/2.83-4.9, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (18.953, 4.182, 2.253, 1.076972),
    2: (7.49, 8.5, 1.843, 1.07738),
    3: (1.162, 15.731, 0.448, 1.080153),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00027591991, -6.4950482e-06, 5.4269906e-08, -1.1988656e-11),
    2: (0.0, 9.6674742e-06, -7.4344148e-06, -2.1624316e-07, 0.0),
    10: (0.0, -0.00088845699, -7.3338461e-05, -8.4030691e-06, 0.0),
    11: (0.0, 0.0015840302, -5.1100785e-05, -1.0257398e-05, 0.0),
    12: (0.0, -9.9503991e-05, 5.1667889e-06, -4.6404411e-07, 0.0),
    13: (0.0, 0.00022481787, -5.222115e-05, 3.1075493e-06, -8.4711411e-08),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-49.811, 1.8, 1.53048),  # 1
        (6.592, 3.8, None),
        (12.026, 2.4, 1.76182),
        (22.385, d4, None),
        (INF, 0.921, None),  # 5
        (6.748, 3.5, 1.8042),
        (-14.297, 0.01, 1.514),
        (-14.297, 1.373, 1.76182),
        (7.648, 0.9, None),
        (5.044, 2.0, 1.53048),  # 10
        (5.901, d11, None),
        (18.125, 2.7, 1.53048),
        (-25.829, d13, None),
        (INF, 1.0, 1.54426),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6977778B2/example-1")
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
