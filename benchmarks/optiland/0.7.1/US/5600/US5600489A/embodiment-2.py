"""Zoom lens for a copying machine, 6 elements, 209.5 to 185.5 mm, f/7 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d11, d13
    1: (1.517, 1.457, 391.2602),
    2: (13.232, 11.947, 244.1821),
    3: (14.0, 11.0, 524.2146),
}


def rows(d2, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-155.19, 3.6, 1.5182),  # 1
        (2083.9, d2, None),
        (52.85, 5.5, 1.713),
        (100.24, 0.3, None),
        (53.45, 5.0, 1.713),  # 5
        (96.42, 3.7, None),
        (1163.05, 3.0, 1.5927),
        (37.46, 4.6, None),
        (INF, 5.0, None),
        (77.57, 5.8, 1.7495),  # 10
        (-240.25, d11, None),
        (120.34, 3.5, 1.5407),
        (69.3, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600489A/embodiment-2")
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
