"""Macro lens, 14 elements, 180 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d18, d19, d24, d29
    1: (INF, 0.32, 18.31, 41.2, 12.19, 67.742),
    2: (416.7, 9.6, 9.03, 24.49, 28.9, 67.742),
    3: (248.02, 17.05, 1.57, 7.21, 46.19, 67.742),
}


def rows(d13, d18, d19, d24, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (284.394, 6.0, 1.51633),  # 1
        (-107.841, 0.2, None),
        (96.736, 5.39, 1.497),
        (-423.127, 2.15, None),
        (-126.816, 2.7, 1.834),  # 5
        (1613.151, 0.2, None),
        (102.461, 4.5, 1.497),
        (352.644, 21.7, None),
        (56.856, 2.5, 1.84666),
        (39.356, 0.73, None),  # 10
        (45.771, 5.77, 1.60311),
        (-200.072, 2.0, None),
        (INF, d13, None),
        (-450.819, 1.8, 1.83481),
        (37.489, 3.64, None),  # 15
        (-73.773, 1.6, 1.66672),
        (33.348, 4.16, 1.84666),
        (727.193, d18, None),
        (INF, d19, None),
        (4240.107, 2.8, 1.7725),  # 20
        (-126.763, 0.15, None),
        (115.669, 5.5, 1.713),
        (-39.405, 2.0, 1.60342),
        (85.247, d24, None),
        (INF, 11.36, None),  # 25
        (-30.3, 3.0, 1.84666),
        (-34.363, 0.15, None),
        (68.923, 4.0, 1.713),
        (129.681, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7145735B2/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
out["m2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
out["m3"] = magnification(lens)
print(json.dumps(out))
