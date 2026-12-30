"""Zoom lens, 7 elements, 5.02 to 14.5 mm, f/2.84 to 5.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (12.0, 4.0, 1.346, 1.0004),
    2: (4.628, 9.965, 1.146, 1.000753),
    3: (1.894, 15.443, 1.346, 1.000549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.642, 9.228168e-05, -3.438605e-06, 3.772979e-07, -1.120333e-08),
    6: (-1.95, -6.632119e-05, -1.910034e-05, 4.364795e-06, -4.848686e-07),
    12: (-3.75, -1.259369e-05, -9.450508e-06, -3.946424e-07, 4.7e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (104.066, 1.5, 1.80432),  # 1
        (5.331, 2.5, None),
        (9.019, 2.05, 1.92286),
        (15.838, d4, None),
        (INF, 0.6, None),  # 5
        (8.187, 1.8, 1.5145),
        (-16.3, 0.2, None),
        (5.422, 2.25, 1.7859),
        (-8.995, 0.8, 1.72825),
        (3.049, d10, None),  # 10
        (21.331, 2.5, 1.58323),
        (-9.849, d12, None),
        (INF, 1.7, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6757111B2/embodiment-1")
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
