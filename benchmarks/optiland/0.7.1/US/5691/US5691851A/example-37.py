"""Zoom lens, 5 elements, 28.84 to 82.59 mm, f/4.1 to 9. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d7, d9, d11
    1: (8.0, 1.69, 0.67, 17.33, 6.687116),
    2: (15.93, 6.52, 6.31, 0.53, 42.198547),
    3: (0.8, 6.97, 9.53, 0.93, 64.765958),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (5.916, -2.317e-05, 1.248e-07, -1.129e-08),
    9: (-1.654, -4.728e-05, 3.065e-09, 2.003e-10),
    10: (0.6679, 4.738e-06, 9.728e-08, 1.586e-10),
}  # fmt: skip


def rows(d2, d4, d7, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-91.64, 1.3, 1.497),  # 1
        (32.58, d2, None),
        (13.99, 2.5, 1.618),
        (149.34, d4, None),
        (INF, 4.05, None),  # 5
        (-20.75, 2.8, 1.80518),
        (-128.0, d7, None),
        (-3864.74, 4.5, 1.7725),
        (-16.22, d9, None),
        (-19.92, 1.8, 1.65844),  # 10
        (-148.2, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-37")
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
