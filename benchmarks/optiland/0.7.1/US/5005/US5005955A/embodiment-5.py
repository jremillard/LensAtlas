"""Viewfinder, 5 elements, 9 to 16.2 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d8
    1: (6.7014, 0.5268),
    2: (0.6684, 6.5387),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3, -0.0001893, 3.937e-05, -7.224e-06, 2.212e-07),
    8: (-0.45, 0.0009159, 5.946e-05, -2.361e-06, 3.005e-07),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-40.418, 1.0, 1.49108),  # 1
        (4.089, 1.3, None),
        (5.657, 1.8, 1.49108),
        (12.286, d4, None),
        (6.0, 2.6, 1.49108),  # 5
        (-20.38, 1.6, None),
        (-6.474, 1.8, 1.49108),
        (-6.332, d8, None),
        (INF, 18.4, 1.49108),
        (-12.277, 1.0, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005955A/embodiment-5")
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
