"""Zoom lens, 5 elements, 5.23 to 14.6 mm, f/3.25 to 4.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10
    1: (26.01, 0.0),
    2: (3.36, 9.14),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.33, 4.224e-05, -5.674e-07, 2.4e-09),
    2: (-1.31, 0.0008976, 1.153e-06, 0.0),
    6: (0.19, -0.0001135, -7.875e-07, -2.9e-08),
    7: (-3.9, 0.0005824, 3.645e-06, 2.8e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (564.0, 1.4, 1.5108),  # 1
        (4.61, 4.14, None),
        (9.199, 2.38, 1.7343),
        (13.48, d4, None),
        (INF, 0.88, None),  # 5
        (6.77, 2.74, 1.5108),
        (-55.2, 1.57, None),
        (INF, 1.0, 1.83932),
        (5.8, 3.07, 1.48914),
        (-8.946, d10, None),  # 10
        (INF, 1.75, 1.51872),
        (INF, 11.95, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995925B2/embodiment-1")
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
