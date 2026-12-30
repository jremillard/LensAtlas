"""Zoom lens, 10 elements, 7.54 to 25.81 mm, f/2.5 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (1.25, 13.6, 6.67, 2.4, 3.44811),
    2: (9.15, 5.7, 4.1, 4.97, 3.446613),
    3: (12.54, 2.31, 2.83, 6.24, 3.446622),
}


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (113.798, 1.3, 1.80518),  # 1
        (38.819, 4.0, 1.51633),
        (-109.888, 0.15, None),
        (22.278, 2.9, 1.6968),
        (92.355, d5, None),  # 5
        (-1280.024, 1.0, 1.7725),
        (7.38, 1.95, None),
        (150.139, 0.8, 1.7725),
        (11.845, 1.07, None),
        (11.195, 1.8, 1.84666),  # 10
        (41.289, d11, None),
        (INF, d12, None),
        (37.119, 2.5, 1.56732),
        (-18.317, 0.15, None),
        (9.227, 2.5, 1.7725),  # 15
        (-181.158, 0.22, None),
        (-38.723, 4.8, 1.84666),
        (6.77, 0.81, None),
        (21.487, 2.4, 1.62299),
        (-16.865, d20, None),  # 20
        (INF, 6.45, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4991942A/example-7")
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
