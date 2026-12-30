"""Zoom lens, 5 elements, 7.25 to 20.64 mm, f/2.7 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d9, d15
    1: (16.25, 4.8, -0.00866),
    2: (7.45, 9.64, -0.012218),
    3: (2.0, 18.17, -0.019705),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.7398e-05, -1.4171e-06, 8.8e-08),
    4: (0.0, -0.00021862, 5.1925e-07, 0.0),
    6: (0.0, -0.00032331, -5.4123e-06, 9.9049e-08),
    7: (0.0, 0.00028664, -4.7358e-06, 6.8722e-08),
}  # fmt: skip


def rows(d4, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (51.813, 0.9, 1.7725),  # 1
        (7.251, 2.72, None),
        (20.298, 2.4, 1.80518),
        (83.771, d4, None),
        (INF, 0.7, None),  # 5
        (7.327, 2.5, 1.72916),
        (-18.987, 0.1, None),
        (16.947, 3.73, 1.92286),
        (4.634, d9, None),
        (23.922, 2.8, 1.72916),  # 10
        (-24.519, 2.73, None),
        (INF, 1.51, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6917476B2/embodiment-3")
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
