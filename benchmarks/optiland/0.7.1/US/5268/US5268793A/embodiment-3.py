"""Zoom lens, 7 elements, 40.1 to 5.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d19
    1: (22.633, 1.4, 6.5, 1.7, 4.034748),
    2: (18.35, 5.684, 3.366, 4.834, 4.034891),
    3: (1.2, 22.833, 4.507, 3.693, 4.035884),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.0002364, 1.0225e-05, -5.5733e-07, 1.9161e-08),
    10: (0.0, -0.00013682, -2.8296e-06, 9.0154e-08, -2.3309e-09),
    15: (0.0, 7.1074e-05, -2.2303e-06, 7.4298e-08, -1.3262e-09),
}  # fmt: skip


def rows(d4, d8, d9, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (23.497, 1.2, 1.8335),  # 1
        (15.787, 1.0, None),
        (17.175, 3.6, 1.7725),
        (651.254, d4, None),
        (-83.008, 1.0, 1.7725),  # 5
        (6.054, 2.4, None),
        (15.967, 1.9, 1.8335),
        (31.154, d8, None),
        (INF, d9, None),
        (27.356, 2.7, 1.7725),  # 10
        (-35.609, 3.0, None),
        (41.327, 1.1, 1.8335),
        (11.925, 1.5, None),
        (20.469, 3.7, 1.60311),
        (-10.089, d15, None),  # 15
        (INF, 4.84, 1.5168),
        (INF, 2.6, None),
        (INF, 0.59, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268793A/embodiment-3")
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
