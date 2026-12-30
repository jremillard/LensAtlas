"""Zoom projection lens, 12 elements, 36.8 to 47.4 mm, f/2.34 to 2.76. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d15, d20, d30
    1: (8.71, 0.9, 9.35, 0.6, 0.840302),
    2: (1.22, 7.13, 6.97, 4.24, 0.831491),
}


def rows(d6, d13, d15, d20, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (150.04, 2.36, 1.834),  # 1
        (-696.122, 0.15, None),
        (82.762, 1.5, 1.487),
        (20.236, 8.31, None),
        (-38.521, 1.3, 1.581),  # 5
        (-616.553, d6, None),
        (60.301, 3.59, 1.834),
        (-86.15, 3.5, None),
        (45.137, 5.25, 1.596),
        (-28.384, 1.1, 1.84),  # 10
        (-99.31, 9.19, None),
        (-59.23, 1.61, 1.773),
        (-32.257, d13, None),
        (-332.636, 0.85, 1.487),
        (27.666, d15, None),  # 15
        (-15.568, 1.54, 1.728),
        (52.406, 8.34, 1.487),
        (-24.55, 0.15, None),
        (-168.986, 4.63, 1.72),
        (-37.428, d20, None),  # 20
        (72.965, 7.06, 1.72),
        (-77.213, 12.0, None),
        (INF, 32.0, 1.516),
        (INF, 0.0, None),
        (INF, 0.8, 1.52),  # 25
        (INF, 0.0, None),
        (INF, 1.7, 1.52),
        (INF, 0.0, None),
        (INF, 0.5, 1.52),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6636361B2/embodiment-3")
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
