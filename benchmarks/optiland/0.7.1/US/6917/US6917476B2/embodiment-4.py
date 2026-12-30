"""Zoom lens, 5 elements, 8 to 24.03 mm, f/2.7 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d9, d15
    1: (17.29, 4.92, -0.001345),
    2: (9.04, 8.97, -0.00072),
    3: (2.0, 19.37, -0.012634),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.8427e-05, -1.6679e-06, 4.3529e-08),
    4: (0.0, -0.0002387, -6.2834e-07, 0.0),
    6: (0.0, -0.00011983, -2.584e-06, 0.0),
    8: (0.0, -0.00045509, -8.646e-06, 1.636e-07),
}  # fmt: skip


def rows(d4, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (35.725, 0.9, 1.83481),  # 1
        (7.646, 2.17, None),
        (13.231, 2.4, 1.84666),
        (25.272, d4, None),
        (INF, 0.7, None),  # 5
        (7.11, 2.5, 1.7725),
        (-28.219, 0.2, None),
        (18.266, 3.5, 1.92286),
        (4.88, d9, None),
        (30.098, 2.8, 1.6968),  # 10
        (-21.514, 2.95, None),
        (INF, 1.51, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6917476B2/embodiment-4")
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
