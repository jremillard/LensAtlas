"""Zoom lens, 6 elements, 7.05 to 19.74 mm, f/3.51 to 5.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.35  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (16.19, 3.69, 2.0, 1.678802),
    2: (2.09, 3.69, 12.98, 1.660683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.09085, 9.23161e-05, 5.13572e-07, 1.54307e-09, 5.23467e-11),
    6: (-1.03466, 0.000114157, -4.40343e-06, -1.50076e-08, -9.51419e-11),
    8: (-0.37537, -0.000594183, -1.53468e-06, -9.71282e-09, -5.45055e-11),
    9: (-2.01293, -0.0002167, 1.29716e-06, 5.4675e-09, -7.27697e-11),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (67.16, 1.94, 1.8061),  # 1
        (5.998, 2.17, None),
        (8.078, 2.26, 1.84665),
        (12.316, d4, None),
        (INF, 1.02, None),  # 5
        (7.333, 2.2, 1.5938),
        (-40.541, 0.84, None),
        (13.712, 1.87, 1.5938),
        (-19.337, 1.35, None),
        (-60.842, 1.1, 1.84665),  # 10
        (5.191, d11, None),
        (11.664, 2.07, 1.69894),
        (202.093, d13, None),
        (INF, 3.0, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6351337B1/embodiment-1")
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
