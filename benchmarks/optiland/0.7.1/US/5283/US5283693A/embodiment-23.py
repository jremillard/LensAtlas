"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (18.728, 8.55, 36.659323),
    2: (8.755, 18.118, 36.658219),
    3: (1.5, 31.263, 36.659163),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.3483e-05, -1.9746e-07, 1.9058e-09, -8.6483e-12, 2.3793e-14),
    3: (0.0, -9.4605e-05, 3.9144e-08, -3.4518e-09, -1.3838e-11, -6.7019e-15),
    4: (0.0, -8.2213e-05, 1.966e-07, -7.6263e-09, 5.7621e-11, -2.2104e-13),
    6: (0.0, -8.8609e-06, -5.825e-08, 6.2214e-10, -7.0746e-12, 4.2625e-14),
    8: (0.0, 7.0467e-05, 1.6893e-07, -6.1804e-09, 1.7539e-12, -7.6304e-14),
    9: (0.0, 0.00014195, 3.4389e-07, 2.1065e-09, -1.772e-11, -4.1558e-13),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-342.711, 1.515, 1.765),  # 1
        (19.145, 4.738, None),
        (42.2, 4.222, 1.7552),
        (199.223, d4, None),
        (INF, 3.0, None),  # 5
        (14.487, 6.2, 1.5817),
        (-193.57, 4.464, None),
        (-59.348, 3.061, 1.84666),
        (733.536, d9, None),
        (40.277, 2.0, 1.7552),  # 10
        (33.55, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-23")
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
