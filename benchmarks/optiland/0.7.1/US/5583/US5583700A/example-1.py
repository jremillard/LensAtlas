"""Zoom lens, 21 elements, 9.5 to 123.5 mm, f/1.7 to 2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 19
EPD = 0.47  # no value depends on it

POSITIONS = {  # d8, d15, d18, d39
    1: (0.8, 34.37, 10.5, 8.288695),
    2: (13.33, 19.86, 12.48, 8.292005),
    3: (28.62, 3.07, 13.99, 8.284239),
    4: (40.37, 0.88, 4.42, 8.282756),
    5: (41.46, 3.16, 1.06, 8.261742),
}

ASPHERES = {  # surface: K, A8, A10
    15: (0.0, -5.03e-11, 3.197e-13),
}  # fmt: skip


def rows(d8, d15, d18, d39):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (1325.19, 2.5, 1.81265),  # 1
        (106.2, 3.74, None),
        (202.27, 9.23, 1.43496),
        (-140.9, 0.15, None),
        (79.68, 10.83, 1.49845),  # 5
        (-208.3, 0.15, None),
        (49.78, 6.74, 1.69979),
        (101.55, d8, None),
        (117.03, 1.0, 1.88814),
        (21.59, 4.03, None),  # 10
        (-90.56, 0.8, 1.80811),
        (86.01, 4.16, None),
        (-19.32, 0.8, 1.77621),
        (54.23, 4.42, 1.85501),
        (-31.98, d15, None),  # 15
        (-28.47, 0.9, 1.77621),
        (47.68, 3.35, 1.81265),
        (-323.1, d18, None),
        (INF, 1.97, None),
        (143.46, 5.63, 1.72794),  # 20
        (-31.98, 0.1, None),
        (84.13, 6.57, 1.50014),
        (-25.3, 1.4, 1.88814),
        (-262.85, 0.1, None),
        (50.79, 7.89, 1.51356),  # 25
        (-23.63, 1.5, 1.80811),
        (89.14, 20.14, None),
        (179.23, 8.06, 1.48915),
        (-34.74, 0.15, None),
        (-489.23, 1.5, 1.83932),  # 30
        (35.12, 7.02, 1.48915),
        (-156.54, 0.15, None),
        (201.01, 6.82, 1.51314),
        (-39.76, 1.4, 1.83932),
        (-57.6, 0.15, None),  # 35
        (51.2, 5.29, 1.48915),
        (-242.74, 3.4, None),
        (INF, 55.5, 1.51825),
        (INF, d39, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583700A/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^2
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
