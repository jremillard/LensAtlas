"""Zoom lens, 7 elements, 28.99 to 81.9 mm, f/4.95 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d13, d15
    1: (0.5, 3.68, 10.88, 6.758139),
    2: (8.55, 11.49, 4.97, 26.650454),
    3: (13.27, 15.27, 3.0, 38.958489),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.16765, 1.2251e-05, 4.52854e-07, -1.8723e-09, -1.7697e-13),
    14: (-0.604346, 0.000117531, 2.17127e-07, -3.18452e-09, 1.17026e-11),
}  # fmt: skip


def rows(d4, d7, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (225.529, 3.5, 1.48749),  # 1
        (-32.259, 0.1, None),
        (-32.785, 1.2, 1.846659),
        (-181.475, d4, None),
        (15.377, 2.11, 1.728249),  # 5
        (27.777, 2.63, None),
        (INF, d7, None),
        (-9.906, 1.0, 1.834),
        (-23.415, 0.1, None),
        (54.73, 3.64, 1.48749),  # 10
        (-13.454, 0.1, None),
        (189.135, 3.26, 1.583126),
        (-16.324, d13, None),
        (-10.255, 2.0, 1.66532),
        (-2382.928, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5587840A/example-6")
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
