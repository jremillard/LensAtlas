"""Zoom lens, 8 elements, 39.54 to 84.78 mm, f/3.8 to 7.7. Optiland 0.7.1.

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

POSITIONS = {  # d9, d17
    1: (12.1, 7.571695),
    2: (6.09, 24.363669),
    3: (1.88, 49.562689),
}


def rows(d9, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (16.16, 2.25, 1.58267),  # 1
        (65.3, 1.5, None),
        (-18.38, 2.31, 1.72342),
        (25.47, 0.31, None),
        (41.86, 4.76, 1.51633),  # 5
        (-16.8, 0.16, None),
        (64.91, 1.96, 1.56384),
        (-30.0, 1.2, None),
        (INF, d9, None),
        (-44.66, 2.83, 1.62004),  # 10
        (-17.18, 2.61, None),
        (-15.01, 1.1, 1.6968),
        (-94.74, 1.22, None),
        (-32.14, 1.5, 1.60311),
        (-37.74, 1.92, None),  # 15
        (-20.26, 1.3, 1.6968),
        (-49.44, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5113287A/example-8")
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
