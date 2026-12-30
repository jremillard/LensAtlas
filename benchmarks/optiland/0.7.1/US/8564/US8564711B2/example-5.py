"""Zoom lens, 11 elements, 4.72 to 108.36 mm, f/2.67 to 7.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d11, d17, d19, d21
    1: (0.3, 20.01, 2.76, 2.14, 6.96),
    2: (5.31, 11.37, 5.87, 3.74, 6.22),
    3: (14.82, 7.72, 8.57, 6.49, 4.14),
    4: (20.45, 2.8, 14.65, 8.25, 2.51),
    5: (26.2, 1.2, 12.29, 15.61, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00014, -4.21e-07, -1.31e-07, 0.0),
    9: (0.0, 0.00018, -7.58e-08, -1.31e-09, -2e-09),
    13: (0.0, -0.000203, 1.18e-05, -8.15e-07, 0.0),
    14: (0.0, 0.000289, 1.26e-05, -1.09e-06, 6.59e-09),
    20: (0.0, -1.26e-06, -4.38e-06, -1.03e-09, -1.06e-12),
    21: (0.0, -1.36e-08, 4.24e-07, -6.3e-07, 1.82e-08),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (39.669, 0.9, 2.00069),  # 1
        (27.536, 3.0, 1.59282),
        (INF, 0.1, None),
        (24.238, 2.1, 1.497),
        (61.917, d5, None),  # 5
        (31.742, 0.4, 1.883),
        (6.26, 3.55, None),
        (-9.961, 0.3, 1.7432),
        (26.421, 0.3, None),
        (15.468, 1.92, 1.94595),  # 10
        (INF, d11, None),
        (INF, 0.0, None),
        (6.865, 2.03, 1.58913),
        (2923.081, 1.15, None),
        (15.797, 0.4, 1.91082),  # 15
        (4.928, 2.9, 1.51633),
        (-12.135, d17, None),
        (-39.624, 0.6, 1.5254),
        (8.272, d19, None),
        (18.547, 2.1, 1.497),  # 20
        (-14.713, d21, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8564711B2/example-5")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
