"""Zoom lens, 7 elements, 36 to 101.53 mm, f/5.7 to 9.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d13, d15
    1: (1.78, 2.85, 12.1, 10.036166),
    2: (5.03, 7.38, 8.06, 25.114866),
    3: (9.48, 13.12, 4.76, 52.032645),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.47709, -8.3996e-06, -4.78226e-08, 1.24395e-08, -5.55459e-11),
    14: (-0.548363, 0.000119084, -5.86041e-07, 7.76439e-09, -3.09727e-11),
}  # fmt: skip


def rows(d4, d7, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (129.613, 3.31, 1.48749),  # 1
        (-41.987, 0.15, None),
        (-36.65, 1.2, 1.846659),
        (-442.148, d4, None),
        (15.233, 2.56, 1.728249),  # 5
        (25.305, 2.5, None),
        (INF, d7, None),
        (-11.94, 1.0, 1.834),
        (-27.182, 0.2, None),
        (33.385, 3.53, 1.48749),  # 10
        (-19.908, 0.1, None),
        (-195.732, 3.5, 1.583126),
        (-15.817, d13, None),
        (-9.897, 1.5, 1.66532),
        (-116.419, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5587840A/example-7")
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
