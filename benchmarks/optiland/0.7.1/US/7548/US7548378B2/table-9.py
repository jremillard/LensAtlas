"""Zoom projection lens, 14 elements, 15.91 to 30.79 mm, f/2.29 to 3.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d15, d24, d28
    1: (1.27, 5.66, 24.94, 34.0, 0.4885068),
    2: (6.67, 4.12, 11.69, 43.38, 0.4959104),
    3: (4.16, 3.25, 0.79, 57.66, 0.49869),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.132458, 3.73134e-05, -1.14153e-07, 1.36157e-09, -8.4555e-12, 2.77244e-14),
    19: (0.0, 1.86235e-05, 1.31128e-08, -5.77849e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d15, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (189.782, 2.2, 1.56732),  # 1
        (-400.0, d2, None),
        (80.203, 2.01, 1.80139),
        (14.206, 5.84, None),
        (-26.713, 1.4, 1.8042),  # 5
        (34.704, 5.41, 1.61293),
        (-16.467, 0.94, None),
        (-13.629, 1.4, 1.8061),
        (-41.297, 0.2, None),
        (INF, 2.64, 1.80518),  # 10
        (-35.68, d11, None),
        (-16.491, 1.4, 1.64769),
        (-22.543, 0.2, None),
        (INF, 2.37, 1.497),
        (-48.818, d15, None),  # 15
        (28.103, 5.56, 1.497),
        (-49.743, 8.03, None),
        (-30.999, 2.0, 1.80486),
        (-49.216, 10.25, None),
        (-152.256, 3.26, 1.72825),  # 20
        (-29.833, 0.3, None),
        (400.0, 1.2, 1.8061),
        (19.267, 6.61, 1.497),
        (-52.081, d24, None),
        (-100.0, 3.0, 1.7725),  # 25
        (-44.0, 0.66, None),
        (INF, 3.0, 1.48745),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7548378B2/table-9")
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
