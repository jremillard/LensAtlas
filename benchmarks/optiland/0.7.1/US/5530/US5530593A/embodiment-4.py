"""Zoom lens, 13 elements, 39 to 90.003 mm, f/4.04 to 7.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d19, d25
    1: (2.9999, 4.477, 13.5729, 6.885295),
    2: (8.8761, 4.6135, 7.5602, 21.576072),
    3: (16.5386, 1.498, 3.0131, 40.733691),
}


def rows(d6, d12, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-283.994, 1.5, 1.84042),  # 1
        (28.414, 1.4, None),
        (31.513, 5.8, 1.49782),
        (-123.349, 0.1, None),
        (33.106, 5.5, 1.59319),  # 5
        (-84.046, d6, None),
        (-31.488, 1.2, 1.80411),
        (17.072, 3.0, 1.74077),
        (-62.389, 1.4, None),
        (-64.722, 1.5, 1.49782),  # 10
        (-23.955, 2.0, None),
        (INF, d12, None),
        (-13.794, 5.7, 1.49782),
        (-9.913, 1.4, 1.84666),
        (-16.252, 0.1, None),  # 15
        (-46.718, 2.0, 1.48749),
        (-17.605, 0.1, None),
        (58.479, 1.7, 1.48749),
        (-51.884, d19, None),
        (-27.261, 3.0, 1.80518),  # 20
        (-20.085, 4.2, None),
        (-19.025, 1.3, 1.64),
        (-517.081, 6.0, None),
        (-18.714, 1.4, 1.64),
        (-43.972, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530593A/embodiment-4")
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
