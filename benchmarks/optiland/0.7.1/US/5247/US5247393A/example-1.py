"""Zoom lens, 11 elements, 1 to 7.6 mm, f/2.25 to 3.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d21
    1: (0.11, 1.64, 0.48, 0.8810309),
    2: (1.95, 0.72, 0.34, 1.255505),
    3: (2.43, 0.2, 0.2, 0.882256),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.0012596, -0.000300909, -8.26695e-05),
    12: (0.0, -0.100558, -0.0261664, -0.0258536),
    19: (0.0, 0.108675, 0.184555, -1.04384),
}  # fmt: skip


def rows(d5, d10, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (10.8416, 0.1389, 1.80518),  # 1
        (3.755, 0.5278, 1.51633),
        (-6.1461, 0.0278, None),
        (2.3346, 0.4028, 1.49171),
        (8.6334, d5, None),  # 5
        (1.9804, 0.0694, 1.834),
        (0.9218, 0.2911, None),
        (-1.1804, 0.0694, 1.7725),
        (0.8565, 0.2917, 1.84666),
        (11.5347, d10, None),  # 10
        (INF, d11, None),
        (1.1641, 0.4901, 1.49171),
        (-1.8969, 0.0395, None),
        (-1.4583, 0.0694, 1.84666),
        (-3.87, 0.0278, None),  # 15
        (-6.0276, 0.4167, 1.51633),
        (-1.5302, 1.1111, None),
        (0.943, 0.4672, 1.49171),
        (1.9249, 0.2094, None),
        (-0.9191, 0.0694, 1.84666),  # 20
        (-1.5586, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5247393A/example-1")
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
