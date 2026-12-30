"""Zoom lens, 11 elements, 39.319 to 154.54 mm, f/4.96 to 12.48. Optiland 0.7.1.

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

POSITIONS = {  # d4, d13, d20
    1: (3.70124, 12.41552, 8.287),
    2: (12.2128, 5.84453, 31.19222),
    3: (19.0813, 1.6761, 68.64026),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0893, 7.6179e-05, 4.3848e-08, 1.241e-08, -4.9402e-10),
    14: (-6.4971, 3.3365e-05, 7.5545e-09, 1.2787e-10, 1.0155e-11),
}  # fmt: skip


def rows(d4, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-36.4493, 1.2, 1.84666),  # 1
        (-55.5727, 0.2, None),
        (25.3519, 2.4287, 1.497),
        (-133.6935, d4, None),
        (INF, 1.55, None),  # 5
        (-17.4506, 1.0, 1.7725),
        (8.8387, 3.2826, 1.69895),
        (-82.2223, 0.2, None),
        (28.109, 3.3851, 1.58913),
        (-19.8676, 0.7812, None),  # 10
        (-26.8571, 1.0, 1.80518),
        (26.8571, 3.5757, 1.6968),
        (-14.8017, d13, None),
        (-38.032, 0.25, 1.5254),
        (-47.6271, 1.3, 1.7725),  # 15
        (47.6271, 0.1, None),
        (33.318, 3.5723, 1.80518),
        (-162.7512, 4.5439, None),
        (-14.2928, 1.5, 1.6968),
        (-392.1561, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433940B1/embodiment-2")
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
