"""Zoom lens, 14 elements, 108.61 to 162.92 mm, f/3.6 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d29
    1: (27.16, 199.593312),
    2: (13.01, 234.020736),
    3: (3.57, 268.468681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.8503, 1.912e-07, -3.255e-14, 6.41e-14, -4.41e-17, 1.665e-20),
    29: (-0.2264, 5.806e-07, 2.177e-10, -1.886e-13, 1.482e-16, -3.475e-20),
}  # fmt: skip


def rows(d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (67.0, 5.0, 1.51633),  # 1
        (47.64, 12.65, None),
        (91.73, 3.7, 1.51633),
        (68.01, 8.77, None),
        (55.84, 7.68, 1.51633),  # 5
        (128.14, 4.24, None),
        (-537.03, 2.0, 1.51633),
        (91.96, 34.82, None),
        (-42.11, 2.3, 1.60311),
        (142.93, 0.28, None),  # 10
        (162.1, 6.69, 1.834),
        (-119.41, d12, None),
        (INF, 0.0, None),
        (1113.64, 6.36, 1.51633),
        (-127.45, 3.86, None),  # 15
        (-56.05, 2.7, 1.72),
        (-81.29, 0.19, None),
        (75.45, 12.47, 1.51633),
        (-121.02, 15.51, None),
        (-143.5, 2.69, 1.7859),  # 20
        (124.51, 1.73, None),
        (283.43, 9.09, 1.48749),
        (-68.97, 4.03, None),
        (-55.56, 2.9, 1.8061),
        (-173.15, 0.2, None),  # 25
        (1334.2, 9.03, 1.48749),
        (-75.61, 0.2, None),
        (837.6, 7.38, 1.48749),
        (-104.92, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781349A/example-5")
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
