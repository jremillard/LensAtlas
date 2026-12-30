"""Spotting telescope for a camera with relay zoom, 500 to 1500 mm, example 3. Optiland 0.7.1.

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

POSITIONS = {  # d18, d23, d30
    1: (27.832, 60.33, 56.067),
    2: (11.193, 35.995, 97.042),
    3: (16.388, 14.185, 113.658),
}


def rows(d18, d23, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (INF, 4.5, 1.7335),  # 1
        (154.115, 12.0, 1.49782),
        (-333.0, 0.5, None),
        (150.348, 9.5, 1.49782),
        (INF, 195.137, None),  # 5
        (-135.38, 4.0, 1.72825),
        (-43.874, 2.0, 1.62374),
        (90.1, 27.977, None),
        (99.35, 4.5, 1.51823),
        (-82.48, 2.0, 1.64769),  # 10
        (-310.75, 24.621, None),
        (INF, 57.37, 1.5168),
        (INF, 2.0, None),
        (INF, 107.72, 1.5168),
        (INF, 3.0, None),  # 15
        (INF, 3.0, 1.5168),
        (INF, 31.4, None),
        (INF, d18, None),
        (-365.288, 2.5, 1.71736),
        (59.0, 8.8, 1.6223),  # 20
        (-59.0, 0.5, None),
        (59.0, 5.0, 1.713),
        (365.288, d23, None),
        (18.6, 3.0, 1.713),
        (-39.0, 2.6, None),  # 25
        (-15.3, 1.5, 1.64769),
        (15.3, 5.0, None),
        (-33.6, 1.5, 1.61772),
        (33.6, 3.6, 1.713),
        (-14.02, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US8797646B2/example-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f1"] = focal_length(build(table[18:23]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["f2"] = None  # this program cannot calculate it
print(json.dumps(out))
