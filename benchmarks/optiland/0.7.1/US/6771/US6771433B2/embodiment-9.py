"""Zoom lens, 7 elements, 4.33 to 10.3 mm, f/2.71 to 4.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (11.7, 1.45, 3.52, 0.999949),
    2: (5.41, 5.04, 3.254, 0.999642),
    3: (1.3, 10.74, 2.651, 1.000026),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.00127929, -4.75375e-05, 1.7864e-06, -2.09707e-07, -3.99557e-09, 8.29203e-10, -2.46067e-11, -3.28212e-18),
    8: (0.0, -0.000223927, -9.69866e-06, 1.89347e-06, -1.48145e-07, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.000810959, 4.46654e-05, -1.33415e-06, 3.10407e-07, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -0.000222347, 2.09486e-05, -1.79477e-06, 6.82978e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (29.129, 1.0, 1.7725),  # 1
        (6.828, 1.16, None),
        (16.225, 1.0, 1.7433),
        (4.651, 1.47, None),
        (9.174, 2.39, 1.74077),  # 5
        (INF, d6, None),
        (INF, 1.0, None),
        (5.233, 2.76, 1.72342),
        (-19.253, 0.16, None),
        (-13.695, 0.8, 1.80518),  # 10
        (4.961, 0.18, None),
        (6.324, 2.98, 1.5168),
        (-10.432, d13, None),
        (13.397, 1.6, 1.48749),
        (153.379, d15, None),  # 15
        (INF, 3.25, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771433B2/embodiment-9")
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
