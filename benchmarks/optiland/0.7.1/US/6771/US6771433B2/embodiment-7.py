"""Zoom lens, 8 elements, 4.33 to 10.28 mm, f/2.71 to 4.06. Optiland 0.7.1.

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
    1: (11.68, 1.44, 3.044, 0.9992263),
    2: (5.48, 4.85, 2.873, 0.9983239),
    3: (1.4, 10.18, 2.528, 0.9975021),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.00142635, -6.33122e-05, 2.18856e-06, -1.81517e-07, -1.54734e-08, 5.3851e-10, 7.16118e-11, -4.28124e-12),
    8: (0.0, -0.000271616, -1.37281e-05, 2.07664e-06, -1.81165e-07, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.000917882, 5.21195e-05, -1.0541e-06, 3.21835e-07, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -0.000269023, 3.06885e-05, -2.70949e-06, 9.2438e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (42.748, 1.0, 1.7725),  # 1
        (7.443, 0.89, None),
        (13.728, 1.0, 1.7433),
        (4.394, 1.5, None),
        (8.857, 2.0, 1.72825),  # 5
        (INF, d6, None),
        (INF, 1.0, None),
        (5.337, 2.41, 1.744),
        (-198.17, 0.52, None),
        (-42.607, 0.88, 1.80518),  # 10
        (4.924, 0.21, None),
        (6.33, 2.51, 1.5168),
        (-12.154, d13, None),
        (13.923, 1.68, 1.48749),
        (-117.275, d15, None),  # 15
        (INF, 3.25, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771433B2/embodiment-7")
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
