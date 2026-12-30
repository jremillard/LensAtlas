"""Zoom lens, 9 elements, 1 to 3 mm, f/2.77 to 4.9. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14, d17, d19
    1: (2.48, 0.64, 0.67, 0.194179),
    2: (0.85, 2.19, 0.44, 0.203852),
    3: (0.37, 2.99, 0.53, 0.21095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.137419, -0.193961, -0.335111, -0.188952, -3.10932),
}  # fmt: skip


def rows(d8, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (4.174, 0.34, 1.696797),  # 1
        (-27.819, 0.03, None),
        (2.44, 0.12, 1.712995),
        (1.45, 0.41, None),
        (-3.954, 0.12, 1.743997),  # 5
        (1.198, 0.22, None),
        (1.39, 0.27, 1.84666),
        (2.677, d8, None),
        (INF, 0.1, None),
        (0.69, 0.31, 1.7433),  # 10
        (1.62, 0.07, 1.805181),
        (0.634, 0.12, None),
        (2.777, 0.21, 1.772499),
        (-3.05, d14, None),
        (8.577, 0.07, 1.761821),  # 15
        (2.619, 0.25, 1.719995),
        (-4.376, d17, None),
        (INF, 0.45, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844986B2/embodiment-2")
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
