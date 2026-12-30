"""Zoom lens, 15 elements, 10.46 to 57.92 mm, f/1.2 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.52  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d28
    1: (2.816, 22.888, 16.549, 4.025, 7.369013),
    2: (22.771, 2.932, 2.493, 18.081, 7.37224),
}


def rows(d5, d10, d11, d16, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (176.89, 2.3, 1.80518),  # 1
        (48.64, 8.2, 1.51633),
        (-85.44, 0.15, None),
        (32.26, 4.1, 1.63854),
        (97.78, d5, None),  # 5
        (-118.54, 1.2, 1.7859),
        (17.62, 3.8, None),
        (-25.15, 1.1, 1.60311),
        (20.77, 3.6, 1.84666),
        (334.24, d10, None),  # 10
        (INF, d11, None),
        (146.27, 4.1, 1.65844),
        (-29.62, 0.15, None),
        (35.85, 6.0, 1.65844),
        (-25.88, 1.3, 1.84666),  # 15
        (-173.81, d16, None),
        (-19.86, 1.2, 1.51633),
        (117.72, 7.6, None),
        (102.99, 4.6, 1.65844),
        (-27.17, 3.08, None),  # 20
        (110.25, 1.2, 1.84666),
        (19.4, 3.4, None),
        (-1604.82, 3.4, 1.62299),
        (-29.39, 0.15, None),
        (20.64, 5.4, 1.62299),  # 25
        (-425.86, 2.0, None),
        (INF, 5.5, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4763998A/example-9")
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
print(json.dumps(out))
