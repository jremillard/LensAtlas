"""Viewfinder, 3 elements, 10 to 18 mm, f/6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d6
    1: (11.8219, 18.180304),
    2: (4.5059, 25.506384),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3, -0.0001195, 4.145e-06, -2.224e-07, -2.478e-09),
    6: (0.0, 0.0007988, 0.0001329, -1.317e-05, 9.13e-07),
}  # fmt: skip


def rows(d2, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (116.48, 1.3, 1.49108),  # 1
        (6.213, d2, None),
        (8.162, 3.0, 1.49108),
        (-24.126, 2.0, None),
        (-4.062, 2.0, 1.49108),  # 5
        (-3.977, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005955A/embodiment-2")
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
