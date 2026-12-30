"""Zoom lens, 12 elements, 0.594 to 1.683 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.03  # no value depends on it

POSITIONS = {  # d6, d11, d22
    1: (0.05, 2.06, 0.7345165),
    2: (0.78, 1.63, 0.7344039),
    3: (1.21, 0.9, 0.7355557),
}


def rows(d6, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (8.706, 0.15, 1.805),  # 1
        (2.628, 0.21, None),
        (3.408, 0.43, 1.603),
        (-18.304, 0.01, None),
        (2.278, 0.52, 1.658),  # 5
        (-130.31, d6, None),
        (40.501, 0.08, 1.713),
        (0.999, 0.24, None),
        (-3.78, 0.08, 1.641),
        (1.17, 0.21, 1.847),  # 10
        (4.173, d11, None),
        (2.794, 0.21, 1.717),
        (-3.655, 0.01, None),
        (0.955, 0.42, 1.657),
        (-1.513, 0.04, 1.805),  # 15
        (3.8, 0.08, None),
        (-2.166, 0.19, 1.847),
        (1.03, 0.15, None),
        (5.136, 0.23, 1.713),
        (-1.036, 0.01, None),  # 20
        (1.153, 0.23, 1.641),
        (42.916, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3937562A/table-2")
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
out["f_a"] = focal_length(build(table[0:6]))
out["f_b"] = focal_length(build(table[6:11]))
out["f_c"] = focal_length(build(table[11:22]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
