"""Zoom lens, 14 elements, 7.71 to 21.83 mm, f/2 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d8, d14, d25, d33
    1: (36.63, 1.34, 1.77, 2.25113),
    2: (18.44, 9.39, 11.92, 2.243733),
    3: (4.71, 1.2, 33.85, 2.22841),
}


def rows(d8, d14, d25, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (-87.189, 1.85, 1.80518),  # 1
        (-26.718, 0.3, None),
        (-67.919, 0.6, 1.883),
        (10.618, 21.1, None),
        (INF, 6.1, None),  # 5
        (-24.054, 2.45, 1.834),
        (-13.609, 0.9, 1.48749),
        (-70.444, d8, None),
        (-17.138, 1.4, 1.51742),
        (-20.32, 0.15, None),  # 10
        (-432.818, 3.5, 1.497),
        (-42.602, 0.15, None),
        (157.019, 3.25, 1.497),
        (-91.922, d14, None),
        (18.794, 9.85, 1.497),  # 15
        (-118.328, 0.94, None),
        (131.689, 2.05, 1.497),
        (-652.843, 0.96, None),
        (-65.988, 1.3, 1.7725),
        (161.49, 0.66, None),  # 20
        (66.076, 1.1, 1.834),
        (10.85, 9.2, 1.60311),
        (-23.205, 0.64, None),
        (-17.281, 0.9, 1.8061),
        (-56.048, d25, None),  # 25
        (-79.009, 1.6, 1.48749),
        (-56.828, 3.55, None),
        (INF, 0.81, 1.55),
        (INF, 1.6, 1.52),
        (INF, 0.57, 1.55),  # 30
        (INF, 20.0, 1.58913),
        (INF, 0.8, 1.51633),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414791B1/embodiment-1")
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
