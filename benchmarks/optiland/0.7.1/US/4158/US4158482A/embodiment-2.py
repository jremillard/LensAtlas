"""Camera lens, 9 elements, 1.008 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.38248, 0.05, 1.6968),  # 1
    (0.697671, 0.29, None),
    (8.82301, 0.13, 1.51823),
    (-4.05416, 0.01, None),
    (1.25431, 0.04, 1.6425),  # 5
    (0.504859, 0.23, None),
    (-21.73913, 0.05, 1.70154),
    (0.9285, 0.15, 1.69895),
    (-3.7037, 0.01, None),
    (1.15308, 0.5, 1.6968),  # 10
    (-0.94805, 0.134, None),
    (-0.84184, 0.15, 1.76182),
    (1.46366, 0.0625, None),
    (-1.58479, 0.0963, 1.62041),
    (-0.71378, 0.01, None),  # 15
    (100.0, 0.1, 1.62041),
    (-0.93275, 1.541, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4158482A/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
