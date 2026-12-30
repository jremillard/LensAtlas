"""Zoom lens, 4 elements, 39.48 to 57.97 mm, f/6 to 8.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (15.089, 10.61993),
    2: (12.503, 16.59828),
    3: (8.34, 30.72002),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.4344e-05, -6.7671e-07, 9.188e-08, -2.1076e-09),
    4: (0.0, 0.00011121, -2.5409e-06, 2.2953e-07, -5.552e-09),
    6: (0.0, -6.9582e-05, 7.0969e-07, -2.0378e-08, 1.2684e-10),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-12.806, 1.0, 1.7666),  # 1
        (-33.276, 3.5, None),
        (19.634, 3.0, 1.492),
        (-13.396, d4, None),
        (41.429, 2.45, 1.492),  # 5
        (28.584, 8.29, None),
        (-9.639, 1.0, 1.834),
        (-14.839, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5301065A/embodiment-2")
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
