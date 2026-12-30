"""Zoom lens, 16 elements, 28.8 to 194.05 mm, f/3.37 to 5.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d30
    1: (2.02, 20.4, 6.39, 39.21583),
    2: (19.52, 10.92, 2.68, 60.4579),
    3: (37.4, 1.8, 1.1, 78.71741),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.4896e-06, 8.2215e-09, -5.3162e-11, 2.7795e-13),
    22: (0.0, -1.9979e-05, 1.0821e-08, -1.0725e-11, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (97.2063, 2.0, 1.79504),  # 1
        (43.1354, 7.6, 1.603),
        (230.0059, 0.1, None),
        (53.6011, 5.8, 1.7482),
        (332.4258, d5, None),  # 5
        (145.8451, 1.5, 1.84042),
        (16.7741, 4.85, None),
        (-54.6971, 1.2, 1.79668),
        (71.9243, 0.1, None),
        (31.1827, 4.5, 1.74077),  # 10
        (-43.7549, 1.25, None),
        (-22.0043, 1.2, 1.79668),
        (39.325, 2.6, 1.86074),
        (-556.5762, d14, None),
        (INF, 0.7, None),  # 15
        (33.5095, 3.5, 1.62374),
        (-86.9107, 0.1, None),
        (35.3386, 3.5, 1.48749),
        (-85.2516, 0.9, None),
        (-35.2615, 1.2, 1.80458),  # 20
        (260.8422, d21, None),
        (33.3648, 4.8, 1.5168),
        (-34.8625, 2.0, None),
        (59.9602, 1.5, 1.80384),
        (23.2197, 1.9, None),  # 25
        (152.1363, 2.9, 1.66755),
        (-49.8111, 0.1, None),
        (63.6289, 6.0, 1.57501),
        (-17.0, 1.2, 1.79668),
        (66.6667, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5694253A/embodiment-3")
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
