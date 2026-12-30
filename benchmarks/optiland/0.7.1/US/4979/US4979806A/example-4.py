"""Projection lens, 12 elements, 35.5 to 75.3 mm, f/9.1. Optiland 0.7.1.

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

POSITIONS = {  # d7, d19, d23, d25
    1: (0.54, 6.49, 26.2, 8.85842e-05),
    2: (11.7, 3.01, 18.52, -8.47992e-05),
    3: (22.95, 5.14, 5.14, 3.57816e-05),
}


def rows(d7, d19, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (54.31, 1.9, 1.6129),  # 1
        (-32.37, 0.1, None),
        (99.92, 1.0, 1.7725),
        (32.16, 1.0, None),
        (-18.68, 1.0, 1.7545),  # 5
        (-124.18, 0.1, None),
        (INF, d7, None),
        (30.05, 7.0, 1.4931),
        (-30.72, 2.0, None),
        (-19.85, 2.14, 1.8052),  # 10
        (-31.94, 0.2, None),
        (29.87, 7.0, 1.5168),
        (-39.98, 0.2, None),
        (19.15, 6.0, 1.5168),
        (1350.69, 1.39, None),  # 15
        (-51.89, 2.51, 1.7856),
        (13.32, 3.0, None),
        (34.57, 2.81, 1.62),
        (-93.34, d19, None),
        (-18.7, 2.19, 1.7725),  # 20
        (61.43, 2.7, None),
        (43.22, 4.29, 1.6195),
        (-46.32, d23, None),
        (INF, 3.0, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4979806A/example-4")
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
