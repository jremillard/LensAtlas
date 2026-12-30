"""Zoom lens, 12 elements, 103 to 295.18 mm, f/4.6 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9, d14, d17, d22
    1: (5.09, 30.32, 4.0, 27.36, 44.620164),
    2: (28.86, 19.63, 13.17, 19.28, 53.749789),
    3: (53.59, 9.34, 21.87, 2.46, 71.61764),
}


def rows(d5, d9, d14, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (143.702, 2.7, 1.80518),  # 1
        (82.618, 7.2, 1.48749),
        (-195.67, 0.2, None),
        (59.892, 4.4, 1.48749),
        (134.744, d5, None),  # 5
        (-99.755, 1.3, 1.83481),
        (28.536, 2.42, None),
        (34.301, 3.6, 1.78472),
        (415.447, d9, None),
        (INF, 6.5, None),  # 10
        (-206.016, 1.6, 1.84666),
        (134.483, 2.6, None),
        (142.033, 5.3, 1.6172),
        (-38.583, d14, None),
        (39.05, 6.5, 1.48749),  # 15
        (-38.92, 1.4, 1.834),
        (-101.882, d17, None),
        (596.864, 1.1, 1.83481),
        (39.37, 1.15, None),
        (-207.111, 2.7, 1.78472),  # 20
        (-21.199, 1.1, 1.883),
        (-812.0, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5241421A/example-11")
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
