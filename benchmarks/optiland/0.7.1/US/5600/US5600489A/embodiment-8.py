"""Zoom lens for a copying machine, 5 elements, 209.7 to 185.5 mm, f/7 to 6.4. Optiland 0.7.1.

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

POSITIONS = {  # d2, d9, d11
    1: (1.916, 4.058, 393.7182),
    2: (15.244, 17.917, 241.8334),
    3: (14.998, 18.187, 519.3996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.161e-07, 1.153e-12, -3.057e-13, -2.886e-18),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-129.82, 3.8, 1.5407),  # 1
        (-468.78, d2, None),
        (45.94, 8.3, 1.713),
        (96.84, 6.3, None),
        (-2124.5, 3.1, 1.5927),  # 5
        (42.19, 4.7, None),
        (INF, 0.9, None),
        (74.66, 4.3, 1.7725),
        (-152.41, d9, None),
        (183.22, 5.0, 1.5168),  # 10
        (88.72, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600489A/embodiment-8")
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
