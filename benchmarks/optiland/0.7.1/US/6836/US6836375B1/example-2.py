"""Zoom lens, 6 elements, 5.43 to 10.34 mm, f/2.88 to 3.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (9.72, 1.82, 5.5, 0.792934),
    2: (4.94, 2.69, 7.14, 0.7943525),
    3: (1.83, 3.06, 9.28, 0.7898869),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.69447, 0.00201718, -1.34866e-05, -7.72533e-07, 3.04415e-08),
    6: (0.214569, -0.00100681, -4.46865e-05, -7.87034e-06, -3.05187e-07),
    9: (0.0, 0.00304818, 0.000491291, -5.84486e-05, 7.22716e-06),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (154.287, 1.2, 1.80238),  # 1
        (3.866, 1.4, None),
        (7.306, 1.6, 1.84666),
        (28.371, d4, None),
        (INF, 0.7, None),  # 5
        (4.025, 2.0, 1.7433),
        (-20.592, 0.2, None),
        (593.715, 0.7, 1.83243),
        (4.239, d9, None),
        (33.231, 1.4, 1.603112),  # 10
        (-10.531, d11, None),
        (INF, 2.5, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6836375B1/example-2")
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
