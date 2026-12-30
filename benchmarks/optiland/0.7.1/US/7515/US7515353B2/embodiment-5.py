"""Zoom lens, 11 elements, 4.84 to 46.54 mm, f/1.85 to 2.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21, d23
    1: (0.6, 17.66, 4.33, 4.85, 2.065088),
    2: (9.1, 9.16, 2.2, 6.98, 2.064825),
    3: (17.6, 0.66, 5.77, 3.41, 2.080031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.23141, -0.000187458, -1.24981e-06, -1.18548e-08, -2.91408e-10),
}  # fmt: skip


def rows(d5, d11, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (43.8, 1.05, 1.84666),  # 1
        (20.883, 4.1, 1.60311),
        (-1056.466, 0.18, None),
        (19.89, 2.65, 1.7725),
        (61.879, d5, None),  # 5
        (41.696, 0.6, 2.0),
        (6.0, 2.0, None),
        (-18.236, 0.65, 1.62299),
        (16.608, 1.2, None),
        (13.462, 1.3, 1.92286),  # 10
        (50.962, d11, None),
        (9.206, 2.25, 1.6935),
        (-10264.8, 1.26, None),
        (INF, 2.2, None),
        (26.089, 0.65, 1.84666),  # 15
        (8.202, 0.6, None),
        (29.565, 1.25, 1.6968),
        (-39.192, d18, None),
        (11.878, 2.6, 1.72),
        (-10.473, 0.55, 1.84666),  # 20
        (-42.769, d21, None),
        (INF, 2.4, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7515353B2/embodiment-5")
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
