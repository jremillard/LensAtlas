"""Zoom lens, 9 elements, 26 to 31 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18
    1: (5.02, 36.573),
    2: (1.669, 41.692),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (91.9, 2.54, 1.51823),  # 1
        (1069.19, 0.1, None),
        (42.13, 1.37, 1.804),
        (13.703, 6.45, None),
        (465.0, 1.49, 1.6779),  # 5
        (28.75, 5.19, None),
        (23.27, 1.82, 1.7847),
        (34.7, d8, None),
        (56.7, 4.19, 1.8061),
        (-59.4, 0.1, None),  # 10
        (18.093, 2.31, 1.8061),
        (56.517, 2.37, None),
        (-64.907, 7.24, 1.84666),
        (16.331, 1.12, None),
        (43.469, 2.25, 1.51823),  # 15
        (-23.588, 0.1, None),
        (-89.373, 1.47, 1.51633),
        (-26.047, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4185893A/example-i")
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
