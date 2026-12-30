"""Zoom lens, 4 elements, 36.2 to 77.5 mm, f/3.6 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (11.268, 9.709358),
    2: (6.856, 24.150374),
    3: (3.85, 45.21755),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.00026, -0.00011458, 5.5351e-07, -3.6548e-08, -2.0836e-08, -2.595e-09, -2.6722e-11, -2.2478e-12, 8.7106e-14, 7.0965e-15),
    2: (-0.00467, -3.8673e-06, 7.7894e-07, 4.4881e-07, 5.6878e-08, 5.2402e-09, 2.4177e-11, 1.5321e-12, -2.066e-14, -7.2519e-16),
    4: (0.046, 2.3043e-05, -4.854e-07, -1.0846e-08, 3.3309e-09, 5.9141e-10, -5.333e-11, -4.8335e-12, -6.3408e-14, -6.2213e-16),
    5: (-0.00034, 6.6243e-05, -2.4166e-06, 6.0706e-08, 3.3708e-08, 2.5499e-09, 4.6857e-11, -2.0217e-11, 1.0135e-13, -5.3134e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (67.987, 2.3, 1.75),  # 1
        (30.826, 5.06, None),
        (71.908, 4.13, 1.51728),
        (-11.808, d4, None),
        (-46.863, 3.68, 1.5834),  # 5
        (-31.583, 5.52, None),
        (-10.733, 1.0, 1.7495),
        (-52.397, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-7")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
