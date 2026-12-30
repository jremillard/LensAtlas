"""Zoom lens, 9 elements, 43.53 to 101.43 mm, f/3.63 to 8.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d18
    1: (11.16, 10.580465),
    2: (4.3, 39.375348),
    3: (2.33, 58.666475),
}


def rows(d10, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (20.59, 2.2, 1.64769),  # 1
        (56.61, 2.09, None),
        (-19.53, 5.0, 1.834),
        (19.53, 3.1, 1.51633),
        (-38.66, 0.4, None),  # 5
        (82.89, 2.67, 1.58913),
        (-23.9, 0.15, None),
        (195.42, 2.3, 1.58913),
        (-32.86, 1.2, None),
        (INF, d10, None),  # 10
        (-64.97, 2.93, 1.68893),
        (-21.33, 0.56, None),
        (-41.2, 1.1, 1.6968),
        (-131.22, 2.59, None),
        (-21.47, 1.5, 1.6968),  # 15
        (-66.78, 3.86, None),
        (-15.82, 1.3, 1.7725),
        (-44.23, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5113287A/example-6")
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
