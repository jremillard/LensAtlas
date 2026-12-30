"""Zoom lens, 11 elements, 39.12 to 102 mm, f/4 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14, d22
    1: (3.5, 13.36, 6.455912),
    2: (11.0, 5.87, 26.47582),
    3: (14.51, 2.36, 46.64785),
}


def rows(d6, d14, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-70.0, 1.5, 1.834),  # 1
        (47.0, 0.51, None),
        (43.2, 5.47, 1.58913),
        (-43.2, 0.1, None),
        (30.75, 3.18, 1.58913),  # 5
        (152.239, d6, None),
        (-25.97, 1.2, 1.83481),
        (21.73, 3.09, 1.80518),
        (-86.431, 6.07, None),
        (47.859, 6.68, 1.51633),  # 10
        (-11.97, 1.35, 1.80518),
        (-22.263, 0.1, None),
        (213.954, 1.9, 1.58913),
        (-36.9, d14, None),
        (-102.0, 3.8, 1.80518),  # 15
        (-23.205, 1.76, None),
        (-24.23, 1.3, 1.834),
        (575.504, 3.93, None),
        (-15.8, 1.4, 1.7725),
        (-67.049, 1.0, None),  # 20
        (INF, 2.0, 1.49),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5519538A/embodiment-1")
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
