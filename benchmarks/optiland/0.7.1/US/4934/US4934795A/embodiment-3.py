"""Zoom lens, 12 elements, 9.22 to 53.5 mm, f/1.23 to 1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d12, d23
    1: (1.495, 18.187, 9.457, 4.369844),
    2: (13.848, 14.291, 1.0, 4.348526),
    3: (19.476, 2.495, 7.169, 4.331459),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-9.375534, 0.0, 0.0, 0.0),
    16: (-4.077556, -0.0001066331, 9.030583e-07, -2.32188e-09),
}  # fmt: skip


def rows(d5, d10, d12, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (88.171, 0.9, 1.805),  # 1
        (31.071, 8.103, 1.516),
        (-81.8223, 0.1, None),
        (26.7278, 4.921, 1.691),
        (123.327, d5, None),  # 5
        (-432.666, 0.9, 1.72),
        (11.0422, 3.529, None),
        (-15.8709, 0.9, 1.691),
        (12.0957, 2.792, 1.847),
        (96.1403, d10, None),  # 10
        (53.3691, 3.0, 1.589),
        (-53.7465, d12, None),
        (INF, 2.8, None),
        (15.9201, 8.0, 1.697),
        (-63.489, 2.95, None),  # 15
        (-17.253, 1.5, 1.785),
        (15.9256, 1.916, None),
        (56.9972, 4.5, 1.691),
        (-19.5166, 1.0, None),
        (24.5863, 5.6, 1.607),  # 20
        (-49.7539, 5.0, None),
        (INF, 7.5, 1.516),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4934795A/embodiment-3")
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
