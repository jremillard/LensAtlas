"""Zoom lens with image stabilization, 10 elements, 1 to 7.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d16, d22
    1: (0.09, 2.47, 0.99, 0.6275005),
    2: (0.95, 1.6, 0.59, 1.030659),
    3: (2.42, 0.13, 0.98, 0.6456448),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.000559792, 0.0, 0.0),
    15: (-0.0787402, -0.0281506, -0.0277357, 0.0140493),
    20: (0.0, 0.000522976, -0.0507458, -0.0286992),
}  # fmt: skip


def rows(d8, d13, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.2083, 1.51633),  # 1
        (INF, 0.28, None),
        (8.6537, 0.1528, 1.80518),
        (2.6736, 0.6945, 1.62299),
        (-50.9433, 0.0278, None),  # 5
        (2.9458, 0.4167, 1.8061),
        (9.7227, 0.22, None),
        (INF, d8, None),
        (29.9682, 0.0694, 1.883),
        (0.8233, 0.3123, None),  # 10
        (-0.9646, 0.0694, 1.58144),
        (1.3462, 0.2778, 1.84666),
        (-2.5971, d13, None),
        (INF, 0.1667, None),
        (1.8533, 0.4167, 1.58313),  # 15
        (-11.4523, d16, None),
        (2.8775, 0.0694, 1.84666),
        (1.1272, 0.0347, None),
        (1.2844, 0.5278, 1.58313),
        (-2.3519, 1.1112, None),  # 20
        (INF, 0.7778, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5521758A/example-2")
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
