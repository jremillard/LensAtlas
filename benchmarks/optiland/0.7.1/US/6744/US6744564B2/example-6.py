"""Zoom lens, 9 elements, 1 to 3 mm, f/2.55 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (2.94, 0.53, 0.72, -0.002217035),
    2: (1.48, 1.95, 0.25, 0.0003849942),
    3: (0.25, 3.16, 0.31, 0.009402256),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0292391, 0.0, 0.00235202, 0.00137638),
    8: (0.0, -0.0756772, -0.0516916, -0.105324, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (9.732, 0.17, 1.7725),  # 1
        (1.974, 0.09, None),
        (2.976, 0.22, 1.8061),
        (1.25, 0.33, None),
        (1.747, 0.36, 1.84666),  # 5
        (3.91, d6, None),
        (INF, 0.14, None),
        (0.878, 0.39, 1.8061),
        (4.472, 0.14, 1.84666),
        (0.784, 0.14, None),  # 10
        (4.127, 0.26, 1.72916),
        (-2.569, d12, None),
        (4.461, 0.32, 1.48749),
        (-4.461, d14, None),
        (INF, 0.25, 1.54771),  # 15
        (INF, 0.14, None),
        (INF, 0.14, 1.51633),
        (INF, 0.17, None),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6744564B2/example-6")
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
