"""Compact zoom lens for a small camera, 6 elements, 100 to 275 mm (scaled). Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d14
    1: (154.66, 40.82, 38.15001),
    2: (11.54, 194.1, 40.39421),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.3896, 7.4542e-08, -1.8349e-13, -7.5405e-21, -2.6398e-28),
    6: (-0.6642, 1.2849e-07, 1.924e-13, 7.0744e-21, 2.0011e-28),
    11: (-1.5598, 5.4511e-08, 3.42e-14, -2.6211e-21, -2.8319e-27),
    12: (-4.9972, 1.511e-08, 5.5196e-15, 5.0733e-21, 1.6223e-27),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-5892.7, 13.61, 1.73),  # 1
        (94.0, 15.01, None),
        (105.9, 27.21, 1.86),
        (173.6, d4, None),
        (130.1, 22.61, 1.52),  # 5
        (-195.0, 0.0, None),
        (INF, 5.6, None),
        (85.0, 28.01, 1.84),
        (560.2, 15.01, 1.86),
        (55.9, d10, None),  # 10
        (736.5, 61.22, 1.51),
        (-110.0, 10.6, None),
        (INF, 10.0, 1.52),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6972908B2/embodiment-1")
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
