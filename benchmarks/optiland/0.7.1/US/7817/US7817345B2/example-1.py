"""Zoom projection lens, 15 elements, 21.8 to 31.96 mm, f/1.85 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d11, d17, d25, d31
    1: (3.4, 31.87, 25.31, 1.92, 0.7, 4.911072),
    2: (3.4, 20.11, 23.4, 7.61, 8.68, 4.908102),
    3: (3.4, 7.35, 14.29, 22.16, 16.0, 4.931756),
    4: (4.27, 31.01, 25.31, 1.92, 0.7, 4.909738),
    5: (2.5, 32.78, 25.31, 1.92, 0.7, 4.906068),
    6: (4.27, 6.48, 14.29, 22.16, 16.0, 4.933939),
    7: (2.5, 8.25, 14.29, 22.16, 16.0, 4.926069),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.994e-05, -8.53e-08, 2.529e-10, -3.394e-13, 1.099e-16),
    4: (0.0, 2.05e-05, -9.984e-08, 1.809e-10, -1.919e-14, -8.454e-16),
}  # fmt: skip


def rows(d7, d9, d11, d17, d25, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (40.139, 2.0, 1.805),  # 1
        (20.639, 6.23, None),
        (70.343, 3.2, 1.529),
        (27.417, 12.41, None),
        (-24.445, 1.7, 1.487),  # 5
        (320.652, 5.45, 1.8),
        (-46.628, d7, None),
        (-47.281, 2.85, 1.834),
        (-40.415, d9, None),
        (52.358, 5.2, 1.834),  # 10
        (-669.376, d11, None),
        (169.454, 4.8, 1.487),
        (-27.165, 1.2, 1.806),
        (-173.752, 1.94, None),
        (-44.559, 2.65, 1.805),  # 15
        (-32.271, 0.5, None),
        (INF, d17, None),
        (-81.13, 1.2, 1.8),
        (22.436, 7.3, 1.589),
        (-34.006, 1.8, None),  # 20
        (-22.432, 1.3, 1.8),
        (66.267, 6.1, 1.487),
        (-38.768, 1.22, None),
        (143.991, 8.9, 1.496),
        (-30.799, d25, None),  # 25
        (84.252, 3.85, 1.805),
        (-290.436, 1.3, None),
        (INF, 34.6, 1.516),
        (INF, 4.0, None),
        (INF, 21.0, 1.805),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7817345B2/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
