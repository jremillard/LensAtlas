"""Zoom lens, 8 elements, 36.5 to 102 mm, f/2.86 to 5.9. Optiland 0.7.1.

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

POSITIONS = {  # d4, d16
    1: (27.651, 7.127667),
    2: (10.857, 17.14708),
    3: (0.8, 33.91714),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.086781, -7.69475e-06, -7.99035e-08, 1.26948e-10, -3.56775e-12),
    15: (-0.718346, -2.06582e-05, 2.53964e-08, -7.60646e-10, 2.96837e-12),
}  # fmt: skip


def rows(d4, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-85.106, 0.8, 1.883),  # 1
        (35.156, 1.538, None),
        (38.289, 3.528, 1.84666),
        (218.963, d4, None),
        (19.131, 8.962, 1.51742),  # 5
        (-110.215, 1.351, None),
        (INF, 0.8, None),
        (25.705, 5.581, 1.56965),
        (-25.12, 0.8, 1.84666),
        (47.428, 3.919, None),  # 10
        (INF, 11.932, None),
        (56.689, 7.728, 1.72825),
        (-14.124, 0.8, 1.883),
        (-545.329, 6.809, None),
        (-12.528, 0.8, 1.51728),  # 15
        (-35.185, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-11")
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
