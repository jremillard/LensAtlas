"""Lens for one eye of a stereo endoscope, 8 elements, 1.048 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d9, d11
    1: (3.1, 1.11, 0.31),
    2: (6.1, 0.68, 0.75),
    3: (31.0, 0.25, 1.18),
}


def rows(d9, d11):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.46, 1.883),  # 1
        (1.136, 1.35, None),
        (13.38, 0.46, 1.7725),
        (3.255, 0.39, None),
        (-15.495, 0.77, 1.7725),  # 5
        (-2.684, 0.96, None),
        (37.688, 0.93, 1.7725),
        (-3.478, 0.0, None),
        (INF, d9, None),
        (3.058, 0.77, 1.883),  # 10
        (1.859, d11, None),
        (2.776, 0.76, 1.7725),
        (-5.58, 0.46, None),
        (-3.099, 0.46, 1.92286),
        (6.198, 0.15, None),  # 15
        (4.411, 0.93, 1.7725),
        (-3.874, 0.15, None),
        (INF, 1.55, 1.51633),
        (INF, 0.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11156809B2/example-7")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["f_ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
