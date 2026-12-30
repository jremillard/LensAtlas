"""Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d11, d13
    1: (12.5077, 3.0, 3.1015),
    2: (7.0582, 4.1396, 7.4115),
    3: (2.0, 7.8858, 8.7234),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00047928, -1.612e-06, 1.6422e-08),
    7: (0.0, -0.00022255, -7.7229e-06, -2.7706e-07),
    11: (0.0, 0.0015404, 2.3369e-05, 3.6073e-06),
    15: (0.0, 0.001392, -1.8566e-05, 4.1574e-07),
}  # fmt: skip


def rows(d5, d11, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-11.04, 11.0, 1.5091),  # 1
        (INF, 0.93, None),
        (-6.28, 1.1, 1.744),
        (15.21, 1.93, 1.7215),
        (-12.64, d5, None),  # 5
        (INF, 0.0, None),
        (6.01, 2.52, 1.4875),
        (-18.19, 0.45, None),
        (7.51, 1.88, 1.4875),
        (-30.25, 1.1, 1.7552),  # 10
        (10.28, d11, None),
        (34.25, 1.3, 1.744),
        (5.41, d13, None),
        (24.9, 2.3, 1.5481),
        (-6.29, 0.1, None),  # 15
        (INF, 1.2, 1.5163),
        (INF, 1.34, 1.5477),
        (INF, 0.3, None),
        (INF, 0.75, 1.5163),
        (INF, 1.19, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7079328B2/embodiment-6")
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
