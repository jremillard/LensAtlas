"""Zoom lens, 11 elements, 39.1 to 155.5 mm, f/4.95 to 12.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d16, d22
    1: (0.53, 5.36, 10.19, 9.007844),
    2: (3.39, 5.03, 6.75, 21.704328),
    3: (13.6, 5.51, 0.83, 70.273711),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -4.47988e-05, -7.10101e-07, -1.14534e-09),
}  # fmt: skip


def rows(d4, d9, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-20.774, 0.9, 1.84666),  # 1
        (-28.505, 0.12, None),
        (34.405, 2.4, 1.48749),
        (-34.405, d4, None),
        (-30.555, 0.7, 1.804),  # 5
        (172.837, 1.23, None),
        (557.79, 1.4, 1.84666),
        (-37.266, 0.8, None),
        (INF, d9, None),
        (-11.736, 0.9, 1.66532),  # 10
        (-25.382, 1.27, None),
        (-33.998, 1.95, 1.48749),
        (-11.031, 0.85, None),
        (23.961, 0.8, 1.84666),
        (14.296, 4.0, 1.51633),  # 15
        (-30.694, d16, None),
        (-39.034, 2.65, 1.84666),
        (-16.523, 0.13, None),
        (-19.357, 1.15, 1.772499),
        (94.18, 4.35, None),  # 20
        (-14.104, 1.25, 1.772499),
        (-50.405, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6661584B2/example-8")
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
