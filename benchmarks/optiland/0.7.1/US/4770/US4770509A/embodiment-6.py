"""Zoom lens, 8 elements, 36 to 68.8 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d15
    1: (32.39, 44.049295),
    2: (12.235, 54.413578),
    3: (0.607, 65.826282),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (40.707, 2.2, 1.79668),  # 1
        (22.266, 8.6, None),
        (-148.707, 1.4, 1.79631),
        (48.256, 2.119, None),
        (38.995, 4.7, 1.79504),  # 5
        (673.048, d6, None),
        (37.932, 3.2, 1.78797),
        (645.844, 0.1, None),
        (26.345, 7.086, 1.713),
        (-130.0, 1.5, 1.86074),  # 10
        (64.526, 3.807, None),
        (-128.042, 2.605, 1.80368),
        (20.023, 3.005, None),
        (50.958, 3.2, 1.66755),
        (-35.962, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770509A/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
