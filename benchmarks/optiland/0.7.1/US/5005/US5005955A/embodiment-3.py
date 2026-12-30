"""Viewfinder, 5 elements, 11 to 20 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.55  # no value depends on it

POSITIONS = {  # d4, d8
    1: (9.9, 7.1166),
    2: (1.2594, 15.7087),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.3, 0.0001391, 1.74e-06, -2.301e-07, 7.127e-09, 0.0),
    8: (-0.45, -7.585e-05, 1.068e-05, -2.25e-06, 1.44e-07, -3.8e-09),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (190.445, 1.3, 1.49108),  # 1
        (5.199, 2.5, None),
        (6.58, 2.2, 1.49108),
        (9.594, d4, None),
        (13.608, 3.5, 1.49108),  # 5
        (-13.439, 2.4, None),
        (-4.6, 2.0, 1.49108),
        (-4.634, d8, None),
        (INF, 18.0, 1.49108),
        (-15.223, 2.0, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005955A/embodiment-3")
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
print(json.dumps(out))
