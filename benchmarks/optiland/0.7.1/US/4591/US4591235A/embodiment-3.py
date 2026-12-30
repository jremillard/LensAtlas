"""Zoom lens, 13 elements, 28.8 to 82.5 mm, f/3.6 to 4.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d17, d23
    1: (44.34, 3.9, 18.32, 43.132298),
    2: (15.27, 11.01, 11.21, 50.251861),
    3: (0.8, 20.72, 1.5, 59.94937),
}


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (69.842, 1.7, 1.7725),  # 1
        (30.03, 10.0, None),
        (-3969.87, 5.4, 1.80741),
        (-67.672, 0.12, None),
        (-93.265, 1.6, 1.7725),  # 5
        (40.451, 1.8, None),
        (33.126, 3.0, 1.84666),
        (46.216, d8, None),
        (41.075, 1.1, 1.834),
        (18.877, 8.8, 1.6968),  # 10
        (-37.861, 1.1, 1.75),
        (-97.066, 0.12, None),
        (33.45, 2.7, 1.618),
        (151.381, d14, None),
        (-90.071, 2.2, 1.80518),  # 15
        (-25.171, 1.0, 1.7495),
        (39.435, d17, None),
        (-2221.97, 4.5, 1.671),
        (-27.619, 0.12, None),
        (188.554, 3.2, 1.67),  # 20
        (-70.944, 2.3, None),
        (-26.428, 1.4, 1.7552),
        (-133.035, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4591235A/embodiment-3")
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
