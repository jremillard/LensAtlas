"""Zoom lens, 8 elements, 1 to 3 mm, f/3.23 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d15, d17
    1: (3.06, 0.74, 0.8, 0.21438),
    2: (1.19, 2.25, 0.61, 0.217063),
    3: (0.4, 3.4, 0.78, 0.213925),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.171792, -0.10382, -0.110914, -0.170712, -0.119265),
}  # fmt: skip


def rows(d6, d12, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (11.353, 0.15, 1.48749),  # 1
        (1.953, 0.49, None),
        (-3.809, 0.15, 1.51633),
        (2.862, 0.28, None),
        (2.969, 0.33, 1.84666),  # 5
        (5.113, d6, None),
        (INF, 0.13, None),
        (0.855, 0.4, 1.7433),
        (1.879, 0.09, 1.805181),
        (0.772, 0.14, None),  # 10
        (2.655, 0.25, 1.772499),
        (-4.791, d12, None),
        (15.428, 0.3, 1.696797),
        (-2.134, 0.09, 1.805181),
        (-3.823, d15, None),  # 15
        (INF, 0.55, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844986B2/embodiment-4")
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
