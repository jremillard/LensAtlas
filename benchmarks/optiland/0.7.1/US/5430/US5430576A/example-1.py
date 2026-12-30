"""Zoom lens, 7 elements, 1 to 7.63 mm, f/2.05 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17
    1: (0.24, 2.94, 1.14, 1.010223),
    2: (1.96, 1.22, 0.61, 1.547545),
    3: (2.97, 0.21, 1.26, 0.8958472),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (1.08935, 0.00390611, -0.00071026, 0.000206592),
    5: (0.0, 0.0898408, 0.140631, -0.187998),
    6: (-1.55509, 0.0793396, 0.352572, -0.522655),
    10: (0.0, -0.0266532, 0.00672653, -0.0135897),
    15: (0.0, 0.0016845, 0.00687675, -0.074739),
}  # fmt: skip


def rows(d4, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (3.0209, 0.1538, 1.80518),  # 1
        (2.0522, 0.0769, None),
        (2.0963, 0.8154, 1.60311),
        (-14.4798, d4, None),
        (-1.9074, 0.0923, 1.804),  # 5
        (0.8145, 0.2846, None),
        (1.8666, 0.2615, 1.84666),
        (15.3846, d8, None),
        (INF, 0.18, None),
        (1.9565, 0.4154, 1.58913),  # 10
        (-35.8587, d11, None),
        (2.553, 0.0923, 1.84666),
        (1.1709, 0.0431, None),
        (1.3388, 0.5385, 1.60311),
        (-2.9259, 0.6154, None),  # 15
        (INF, 0.8615, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5430576A/example-1")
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
