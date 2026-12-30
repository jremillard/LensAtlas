"""Spotting telescope for a camera with relay zoom, 500 to 1500 mm, example 5. Optiland 0.7.1.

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
    1: (32.564, 67.013, 62.039),
    2: (14.098, 39.973, 107.548),
    3: (19.874, 15.741, 126.001),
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
        (INF, 2.5, 1.7552),
        (76.1, 8.0, 1.62041),  # 20
        (-76.1, 0.5, None),
        (76.1, 5.0, 1.713),
        (INF, d23, None),
        (20.69, 3.2, 1.713),
        (-45.072, 3.2, None),  # 25
        (-16.37, 1.6, 1.64769),
        (17.16, 5.4, None),
        (-36.45, 1.5, 1.61772),
        (40.0, 4.0, 1.713),
        (-15.08, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US8797646B2/example-5")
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
