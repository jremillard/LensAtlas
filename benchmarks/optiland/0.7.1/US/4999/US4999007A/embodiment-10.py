"""Zoom lens, 5 elements, 5.5 to 11 mm, f/2.8 to 2.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d2, d4, d5, d11
    1: (37.671, 3.164, 4.457, 12.684413),
    2: (19.149, 2.633, 3.179, 13.962625),
    3: (4.634, 1.319, 1.332, 15.810379),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.7239e-05, -2.4124e-08, 7.1417e-11),
    11: (0.0, 0.00023588, 5.2892e-06, -2.7177e-07),
}  # fmt: skip


def rows(d2, d4, d5, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (50.441, 1.0, 1.6968),  # 1
        (13.2267, d2, None),
        (12.9067, 1.7672, 1.74077),
        (43.5215, d4, None),
        (INF, d5, None),  # 5
        (-4.6067, 0.6133, 1.7847),
        (29.0953, 0.3, None),
        (85.3979, 1.2814, 1.7865),
        (-8.4203, 0.0007, None),
        (115.2802, 1.4593, 1.7865),  # 10
        (-7.3823, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4999007A/embodiment-10")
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
