"""Zoom lens, 9 elements, 5.3 to 15.6 mm, f/2.8 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d17, d19, d22
    1: (16.29, 1.15, 1.0, 5.10122),
    2: (7.13, 5.3, 1.61, 5.096468),
    3: (1.6, 15.64, 1.23, 5.106043),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.90292, 0.000129148, -3.20515e-06, 2.417e-07, -5.44885e-09),
    8: (-0.60047, 9.4783e-06, -3.25212e-05, 3.91974e-06, -1.67937e-07),
}  # fmt: skip


def rows(d6, d17, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (16.752, 0.8, 1.6968),  # 1
        (6.487, 2.37, None),
        (-247.64, 0.8, 1.6968),
        (9.847, 1.43, None),
        (14.212, 1.3, 1.82027),  # 5
        (119.878, d6, None),
        (INF, 0.5, None),
        (10.15, 1.48, 1.58313),
        (INF, 0.1, None),
        (5.705, 1.09, 1.6935),  # 10
        (6.867, 1.77, None),
        (14.552, 0.8, 1.84666),
        (5.423, 1.2, None),
        (19.326, 1.4, 1.48749),
        (-13.107, 0.1, None),  # 15
        (6.626, 1.13, 1.48749),
        (8.101, d17, None),
        (21.274, 1.18, 1.48749),
        (-52.058, d19, None),
        (INF, 2.0, 1.5168),  # 20
        (INF, 1.1, 1.54072),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969878A/example-5")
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
