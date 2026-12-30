"""Zoom lens, 8 elements, 29 to 77.8 mm, f/2.9 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14
    1: (9.48, 4.4),
    2: (4.48, 21.21),
    3: (2.0, 43.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 0.00010386, 1.4209e-07, -8.8495e-09, 1.2477e-10, -1.0367e-12, 3.6556e-15),
    7: (0.0, 4.2721e-05, 1.2484e-07, 9.7079e-09, -1.8444e-10, 1.8644e-12, -7.7975e-15),
    8: (0.0, 0.00011339, 4.8165e-07, 1.8776e-08, -5.7571e-10, 8.9994e-12, -4.6768e-14),
}  # fmt: skip


def rows(d7, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-16.202, 5.18, 1.7762),  # 1
        (-48.885, 0.1, None),
        (15.667, 4.4, 1.5343),
        (-42.958, 0.16, None),
        (108.68, 1.0, 1.8127),  # 5
        (23.623, 4.96, 1.4891),
        (-16.06, d7, None),
        (-425.2, 4.04, 1.4891),
        (-35.43, 1.35, None),
        (-14.147, 1.0, 1.7162),  # 10
        (-251.46, 2.8, 1.7617),
        (-22.503, 3.0, None),
        (-10.583, 1.22, 1.7762),
        (-44.445, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4936661A/table-iv")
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
