"""Zoom lens, 13 elements, 76.61 to 196.01 mm, f/3.63 to 4.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d23
    1: (1.66, 24.85, 43.64848),
    2: (29.1, 14.77, 46.41695),
    3: (41.72, 1.5, 59.26943),
}


def rows(d3, d10, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (83.791, 2.74, 1.7618),  # 1
        (44.907, 11.18, 1.61484),
        (-332.153, d3, None),
        (-245.866, 1.9, 1.79952),
        (104.662, 3.33, None),  # 5
        (-64.998, 1.55, 1.713),
        (53.723, 1.45, None),
        (51.766, 4.49, 1.80518),
        (-120.489, 1.55, 1.7725),
        (112.072, d10, None),  # 10
        (185.508, 3.47, 1.713),
        (-98.371, 0.02, None),
        (49.147, 7.09, 1.51633),
        (-65.532, 1.88, 1.7847),
        (138.949, 0.3, None),  # 15
        (36.586, 4.92, 1.51633),
        (160.651, 29.41, None),
        (78.472, 5.04, 1.60717),
        (-81.828, 5.1, None),
        (-25.74, 1.7, 1.7725),  # 20
        (-425.4833, 1.2, None),
        (597.165, 3.0, 1.60717),
        (-257.886, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815829A/embodiment-4")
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
