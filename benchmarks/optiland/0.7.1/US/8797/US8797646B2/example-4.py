"""Spotting telescope for a camera with relay zoom, 500 to 1500 mm, example 4. Optiland 0.7.1.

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
    1: (31.674, 69.65, 60.083),
    2: (13.208, 42.605, 105.593),
    3: (18.984, 18.372, 124.049),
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
        (-400.0, 2.5, 1.71736),
        (71.0, 8.0, 1.62041),  # 20
        (-71.0, 0.5, None),
        (86.166, 5.0, 1.713),
        (-400.0, d23, None),
        (20.12, 3.2, 1.713),
        (-42.73, 3.2, None),  # 25
        (-16.78, 1.6, 1.64769),
        (17.2, 5.4, None),
        (-36.0, 1.5, 1.61772),
        (40.0, 4.0, 1.713),
        (-15.716, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US8797646B2/example-4")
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
