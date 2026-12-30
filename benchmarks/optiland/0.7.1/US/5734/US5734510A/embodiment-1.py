"""Zoom lens, 10 elements, 105 to 135 mm, f/2.8 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d19
    1: (18.5, 39.568934),
    2: (1.2, 87.590748),
}


def rows(d12, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (96.994, 3.9, 1.7725),  # 1
        (-281.792, 7.18, None),
        (32.782, 3.17, 1.834),
        (58.958, 4.24, None),
        (754.691, 1.5, 1.80518),  # 5
        (29.873, 9.49, None),
        (-22.532, 1.8, 1.64769),
        (-49.21, 8.11, 1.7725),
        (-30.769, 0.15, None),
        (163.697, 4.15, 1.734),  # 10
        (-63.53, 1.0, None),
        (INF, d12, None),
        (297.899, 2.66, 1.74077),
        (-109.67, 0.28, None),
        (-389.226, 1.5, 1.883),  # 15
        (21.123, 4.5, 1.5927),
        (72.214, 8.38, None),
        (30.786, 3.0, 1.51633),
        (45.179, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5734510A/embodiment-1")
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
