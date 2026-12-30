"""Zoom projection lens, 13 elements, 1 to 1.6 mm, f/1.7 to 1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10, d13, d15, d22, d26
    1: (1.092, 0.842, 0.259, 0.129, 0.013, -0.021578),
    2: (0.328, 0.125, 0.177, 0.973, 0.73, -0.02148),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.766, -0.09772, 0.04096, -0.006739, 0.0004924),
    4: (-1.058, -0.06427, 0.01758, 0.01408, -0.002787),
}  # fmt: skip


def rows(d6, d10, d13, d15, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (3.13, 0.219, 1.48749),  # 1
        (2.143, 0.313, None),
        (1.683, 0.125, 1.53039),
        (1.012, 1.702, None),
        (-2.922, 0.097, 1.497),  # 5
        (2.922, d6, None),
        (7.67, 0.277, 1.83481),
        (-7.67, 0.013, None),
        (4.683, 0.313, 1.84666),
        (26.011, d10, None),  # 10
        (3.426, 0.431, 1.51823),
        (-2.741, 0.088, 1.84666),
        (31.2, d13, None),
        (4.833, 0.313, 1.68893),
        (-4.208, d15, None),  # 15
        (1.859, 0.082, 1.68893),
        (1.205, 0.619, None),
        (-1.021, 0.081, 1.84666),
        (3.467, 0.501, 1.58913),
        (-1.435, 0.013, None),  # 20
        (8.723, 0.444, 1.72916),
        (-2.308, d22, None),
        (5.418, 0.292, 1.84666),
        (-11.583, 0.712, None),
        (INF, 1.712, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7233447B2/embodiment-2")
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
print(json.dumps(out))
