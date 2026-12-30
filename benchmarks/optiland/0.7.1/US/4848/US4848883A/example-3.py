"""Zoom lens, 18 elements, 200 to 600 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d16, d21, d24, d33
    1: (3.55, 83.2, 6.62, 87.009953),
    2: (52.09, 0.93, 40.35, 86.987599),
}


def rows(d16, d21, d24, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (129.623, 11.5, 1.48749),  # 1
        (372.429, 2.5, None),
        (432.073, 5.3, 1.64769),
        (162.144, 3.0, None),
        (191.984, 10.6, 1.497),  # 5
        (-2433.363, 63.58, None),
        (225.527, 8.7, 1.68893),
        (-426.91, 3.7, None),
        (-243.039, 4.0, 1.7859),
        (176.697, 30.76, None),  # 10
        (896.879, 7.9, 1.497),
        (-182.789, 0.1, None),
        (99.405, 8.7, 1.497),
        (535.16, 1.8, None),
        (-880.52, 3.5, 1.71736),  # 15
        (473.064, d16, None),
        (8446.199, 5.5, 1.80518),
        (-65.876, 2.0, 1.6968),
        (78.034, 4.8, None),
        (-73.708, 2.0, 1.713),  # 20
        (651.228, d21, None),
        (220.244, 9.6, 1.48749),
        (-50.803, 2.3, 1.68893),
        (-97.478, d24, None),
        (70.505, 2.8, 1.62004),  # 25
        (56.971, 6.2, 1.51633),
        (219.459, 94.31, None),
        (286.021, 3.8, 1.69895),
        (-205.467, 12.0, None),
        (-50.341, 1.8, 1.79952),  # 30
        (274.219, 0.98, None),
        (100.666, 5.9, 1.56883),
        (-99.099, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4848883A/example-3")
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
print(json.dumps(out))
