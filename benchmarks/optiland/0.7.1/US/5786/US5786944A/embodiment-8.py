"""Zoom lens, 6 elements, 82 to 158 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (5.025, 17.495, 29.015518),
    2: (13.271, 7.239, 55.004669),
    3: (18.355, 1.0, 80.021759),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -3.9419e-05, 8.1732e-08, -5.0904e-09, 6.3079e-11, -3.2886e-13),
    12: (0.0, -1.0528e-05, 9.688e-08, 2.0231e-09, -2.6508e-11, 2.6108e-13),
    15: (0.0, -3.3714e-05, 3.5844e-07, -8.0989e-09, 1.3636e-10, -7.8402e-13),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (24.753, 7.0, 1.691),  # 1
        (-170.668, 1.18, None),
        (-151.154, 1.98, 1.80741),
        (45.704, d4, None),
        (INF, 0.86, None),  # 5
        (-36.3, 1.0, 1.78831),
        (1509.958, 0.82, None),
        (INF, 3.23, None),
        (265.691, 3.35, 1.48749),
        (-16.318, 0.5, None),  # 10
        (INF, d11, None),
        (-82.136, 1.79, 1.7985),
        (-24.995, 0.94, None),
        (-17.066, 0.8, 1.805),
        (-742.341, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786944A/embodiment-8")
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
