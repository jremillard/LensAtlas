"""Zoom lens, 10 elements, 1 to 11.95 mm, f/1.75 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d21
    1: (0.25, 4.97, 1.34, 1.408767),
    2: (3.96, 1.26, 0.61, 2.136071),
    3: (5.0, 0.22, 1.37, 1.379099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-5.047, 0.0057, -0.01216, 0.008139, -0.002662),
}  # fmt: skip


def rows(d5, d11, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (11.923, 0.32, 1.84666),  # 1
        (6.164, 1.44, 1.603112),
        (-57.938, 0.05, None),
        (5.395, 0.76, 1.712995),
        (14.178, d5, None),  # 5
        (6.003, 0.15, 1.882997),
        (1.515, 0.66, None),
        (-2.588, 0.15, 1.772499),
        (2.545, 0.21, None),
        (3.221, 0.45, 1.84666),  # 10
        (-11.33, d11, None),
        (INF, 0.77, None),
        (3.596, 0.94, 1.603112),
        (-6.875, 0.14, None),
        (-2.682, 0.25, 1.804),  # 15
        (-3.503, d16, None),
        (2.969, 0.17, 1.84666),
        (1.483, 0.99, 1.583126),
        (-4.757, 0.75, None),
        (INF, 0.87, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5712733A/example-2")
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
