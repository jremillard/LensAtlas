"""Zoom lens, 10 elements, 30.8 to 68.504 mm, f/4.1 to 9.1. Optiland 0.7.1.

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

POSITIONS = {  # d12, d18
    1: (11.7446, 3.919817),
    2: (5.8622, 18.167468),
    3: (1.485, 41.749574),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (22.677, 3.3, 1.77279),  # 1
        (32.535, 2.6, None),
        (-34.947, 2.0, 1.84042),
        (11.428, 8.6, 1.58144),
        (-54.425, 0.6, None),  # 5
        (29.087, 2.4, 1.77279),
        (INF, 0.5, None),
        (INF, 3.6, 1.54739),
        (-10.707, 1.7, 1.86074),
        (-16.676, 2.62, None),  # 10
        (INF, 1.2, 1.7495),
        (-98.185, d12, None),
        (-19.316, 3.3, 1.79668),
        (-13.297, 2.5, None),
        (-12.755, 1.2, 1.80411),  # 15
        (-26.0, 3.6, None),
        (-13.0, 1.3, 1.62041),
        (-38.074, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
