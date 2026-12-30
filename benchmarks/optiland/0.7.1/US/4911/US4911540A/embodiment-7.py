"""Zoom lens, 8 elements, 10 to 25 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d6, d8, d24
    1: (0.6, 3.0, 13.992, 0.203264),
    2: (8.626, 3.099, 5.867, 0.205002),
    3: (15.492, 0.8, 1.3, 0.20352),
}


def rows(d2, d6, d8, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (29.8807, 3.2, 1.6968),  # 1
        (INF, d2, None),
        (79.3576, 0.9, 1.6968),
        (12.9097, 2.0, None),
        (-30.3117, 0.9, 1.6968),  # 5
        (36.1067, d6, None),
        (33.0804, 1.6, 1.84666),
        (INF, d8, None),
        (INF, 1.5, None),
        (13.3289, 5.0, 1.7725),  # 10
        (-17.6804, 0.25, None),
        (-11.9299, 1.0, 1.78472),
        (11.9299, 4.4506, None),
        (96.9053, 3.2, 1.7725),
        (-14.0181, 0.15, None),  # 15
        (49.3141, 2.2, 1.7725),
        (-61.4813, 4.6, None),
        (INF, 9.4, 1.51633),
        (INF, 5.1, 1.54771),
        (INF, 0.9, None),  # 20
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),
        (INF, 0.6, 1.48749),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911540A/embodiment-7")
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
