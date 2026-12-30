"""Zoom lens, 13 elements, 36 to 103 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d24
    1: (0.15, 32.612, 50.804),
    2: (15.15, 16.095, 56.322),
    3: (33.15, 0.885, 48.531),
}


def rows(d6, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (328.38416, 2.5, 1.80518),  # 1
        (81.8017, 0.82, None),
        (95.53598, 8.02, 1.62041),
        (-183.65376, 0.15, None),
        (51.85476, 4.83, 1.6516),  # 5
        (203.13189, d6, None),
        (596.67526, 1.0, 1.7859),
        (31.43494, 3.03, None),
        (198.67344, 2.16, 1.80518),
        (-84.98376, 0.7, 1.7859),  # 10
        (22.19917, 2.41, None),
        (25.11164, 2.46, 1.80518),
        (63.75892, d13, None),
        (40.94271, 4.05, 1.62041),
        (-480.44814, 0.15, None),  # 15
        (35.60846, 4.43, 1.62041),
        (-213.79195, 5.69, None),
        (-39.29927, 4.09, 1.6668),
        (26.19201, 3.91, None),
        (1213.80872, 3.41, 1.62299),  # 20
        (-45.00678, 1.17, None),
        (-94.99096, 1.2, 1.60342),
        (36.59736, 5.78, 1.6968),
        (-37.05299, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4380376A/example-3")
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
