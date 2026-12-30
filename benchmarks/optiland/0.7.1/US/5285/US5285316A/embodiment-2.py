"""Zoom lens, 11 elements, 5.563 to 42.751 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d10, d11, d13, d19, d21
    1: (0.5, 7.0, 6.5, 7.5, 0.0, 6.030704),
    2: (3.5, 4.0, 6.5, 6.25, 1.25, 6.03006),
    3: (6.5, 3.0, 4.5, 4.8, 2.7, 6.03693),
    4: (10.5, 2.0, 1.5, 3.86, 3.64, 6.032888),
    5: (12.5, 1.0, 0.5, 6.51, 0.99, 6.035276),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.00294, -7.3863e-05, -1.5729e-06, 7.2735e-09),
    18: (0.2764, -0.00035839, -1.5152e-06, -2.0539e-08),
}  # fmt: skip


def rows(d5, d10, d11, d13, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (41.867, 1.1, 1.81264),  # 1
        (20.302, 5.42, 1.59143),
        (-73.868, 0.2, None),
        (15.688, 3.24, 1.59143),
        (43.289, d5, None),  # 5
        (50.028, 0.72, 1.83929),
        (7.107, 2.51, None),
        (-7.952, 0.72, 1.7762),
        (5.84, 2.24, 1.81264),
        (-149.759, d10, None),  # 10
        (INF, d11, None),
        (13.97624, 2.5, 1.59143),
        (-84.969, d13, None),
        (10.786, 3.0, 1.67341),
        (-17.149, 0.5, None),  # 15
        (-16.579, 0.72, 1.81264),
        (12.562, 0.48, None),
        (13.327647, 2.9, 1.59143),
        (-17.889, d19, None),
        (INF, 6.4, 1.51825),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5285316A/embodiment-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
