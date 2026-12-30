"""Zoom lens, 8 elements, 36.5 to 102.002 mm, f/2.88 to 5.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15
    1: (28.725, 7.08855),
    2: (11.259, 16.8662),
    3: (0.8, 33.22464),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.126719, -5.80456e-06, -6.27907e-08, 4.12196e-10, -2.31451e-12),
    14: (-0.751233, -1.43314e-05, -3.24098e-08, 5.04653e-11, -7.38436e-14),
}  # fmt: skip


def rows(d4, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-83.405, 0.8, 1.883),  # 1
        (32.25, 1.214, None),
        (34.368, 3.894, 1.80518),
        (364.341, d4, None),
        (15.709, 6.746, 1.48749),  # 5
        (-87.196, 0.8, 1.84666),
        (-567.432, 0.8, None),
        (INF, 0.8, None),
        (25.807, 13.495, 1.48749),
        (-11.141, 0.8, 1.883),  # 10
        (1005.622, 11.431, None),
        (96.113, 3.513, 1.74077),
        (-47.797, 9.183, None),
        (-12.686, 0.8, 1.497),
        (-214.117, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-16")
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
