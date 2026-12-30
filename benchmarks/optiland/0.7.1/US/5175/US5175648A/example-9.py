"""Zoom lens, 9 elements, 36.01 to 87.27 mm, f/3.67 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d17
    1: (8.72, 9.33, 12.05079),
    2: (3.86, 5.85, 26.16078),
    3: (0.6, 3.2, 48.01951),
}

ASPHERES = {  # surface: K, A4, A6
    8: (6.33917, 4.16499e-05, 1.40912e-07),
    12: (-10.0555, 3.20941e-05, 4.29281e-07),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-35.351, 1.0, 1.816),  # 1
        (59.807, 1.51, None),
        (37.006, 2.5, 1.71736),
        (214.845, d4, None),
        (39.443, 2.5, 1.62374),  # 5
        (-492.717, 0.3, None),
        (21.979, 3.0, 1.54072),
        (-124.547, 1.0, None),
        (-59.378, 0.8, 1.72825),
        (21.589, 7.78, 1.51633),  # 10
        (-20.126, d11, None),
        (-57.175, 1.5, 1.492),
        (-63.605, 1.0, None),
        (182.052, 4.0, 1.76182),
        (-58.394, 3.8, None),  # 15
        (-11.508, 1.2, 1.741),
        (-197.441, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175648A/example-9")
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
