"""Zoom lens, 4 elements, 7 to 14 mm, f/2.8 to 3.09. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d5, d9
    1: (47.256, 1.0, 4.329, 14.511845),
    2: (23.136, 1.866, 3.082, 15.759111),
    3: (5.647, 0.775, 1.0, 17.840795),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.5175e-06, 9.2098e-09, -2.0519e-11),
    9: (0.0, 0.00050419, -2.4167e-06, 6.1558e-07),
}  # fmt: skip


def rows(d2, d4, d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (103.7703, 1.0, 1.6968),  # 1
        (20.9675, d2, None),
        (14.685, 1.6489, 1.71736),
        (94.4622, d4, None),
        (INF, d5, None),  # 5
        (-5.8073, 1.1163, 1.78472),
        (-92.4892, 0.2236, None),
        (27.8641, 2.0, 1.7865),
        (-6.5513, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4999007A/embodiment-9")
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
