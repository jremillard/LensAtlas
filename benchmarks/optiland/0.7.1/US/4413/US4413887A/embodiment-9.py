"""Zoom lens, 8 elements, 28.09 to 47.5 mm. Optiland 0.7.1.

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

POSITIONS = {  # d8, d16
    1: (23.4, 37.69034),
    2: (0.37, 51.91958),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (134.898, 3.89, 1.49831),  # 1
        (-233.499, 0.1, None),
        (377.021, 1.25, 1.6968),
        (19.288, 8.76, None),
        (-97.151, 1.64, 1.6968),  # 5
        (53.184, 1.54, None),
        (37.855, 5.05, 1.8061),
        (-366.117, d8, None),
        (41.265, 5.98, 1.62041),
        (-76.125, 0.1, None),  # 10
        (20.625, 2.87, 1.62041),
        (53.136, 4.31, None),
        (-67.244, 6.85, 1.7847),
        (19.866, 1.28, None),
        (67.611, 3.35, 1.72342),  # 15
        (-30.241, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4413887A/embodiment-9")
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
out["f_F"] = focal_length(build(table[0:8]))
out["f_R"] = focal_length(build(table[8:16]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
