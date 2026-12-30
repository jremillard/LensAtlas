"""Zoom lens with a lens pair in front that corrects camera shake, 6 elements, 35.9 to 76.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (5.5, 13.0, 9.538086),
    2: (14.65, 3.85, 48.60606),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    5: (-0.02345, -0.000335, -6.04e-06, 1.12e-07, 5.68e-09, -7.51e-10, -1.47e-11, -2.18e-12, -2.63e-13, -2.91e-14),
    6: (0.11027, -0.0003, -5.41e-06, 6.41e-07, 8.35e-08, 6.27e-09, -2.04e-11, -2.56e-12, -2.9e-13, -3.09e-14),
    8: (0.29649, 3.46e-05, -2.5e-07, 8.78e-08, 1.72e-08, 1.6e-09, 2.92e-12, -7.05e-13, -1.51e-13, -2.1e-14),
    9: (-0.02522, 8.16e-05, -6e-06, 5.87e-07, 4.42e-08, -1.84e-09, -3.51e-11, -1.56e-12, 1.98e-13, 5.94e-14),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-1892.2, 1.5, 1.6968),  # 1
        (40.5, 0.5, None),
        (40.0, 2.5, 1.6968),
        (INF, d4, None),
        (23.106, 2.3, 1.5834),  # 5
        (12.604, 4.568, None),
        (39.982, 4.13, 1.51728),
        (-12.342, d8, None),
        (-42.406, 3.68, 1.493),
        (-24.822, 4.825, None),  # 10
        (-10.68, 1.0, 1.6968),
        (-49.657, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5387999A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
