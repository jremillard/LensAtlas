"""Zoom lens, 12 elements, 72.45 to 202.64 mm, f/3.63 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d22
    1: (1.5, 23.89, 41.80035),
    2: (30.63, 13.84, 47.28442),
    3: (42.4, 1.39, 66.86914),
}


def rows(d3, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (84.279, 2.58, 1.7618),  # 1
        (45.557, 10.69, 1.61484),
        (-332.467, d3, None),
        (-578.645, 1.93, 1.79952),
        (79.111, 3.05, None),  # 5
        (-51.36, 1.7, 1.713),
        (97.923, 1.45, None),
        (72.884, 4.78, 1.78472),
        (-61.927, 1.3, None),
        (-59.306, 2.03, 1.7725),  # 10
        (134.616, d11, None),
        (-201.483, 3.74, 1.713),
        (-50.506, 0.1, None),
        (57.135, 7.02, 1.51633),
        (-48.734, 1.88, 1.78472),  # 15
        (-2648.602, 0.3, None),
        (28.927, 5.26, 1.51633),
        (60.932, 41.8, None),
        (-18.974, 1.7, 1.7725),
        (-36.121, 0.5, None),  # 20
        (1495.492, 4.3, 1.60342),
        (-54.786, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815829A/embodiment-6")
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
