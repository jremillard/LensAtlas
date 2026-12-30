"""Endoscope objective, 13 elements, 1 to 2.188 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d12, d15, d24
    1: (8.44, 0.1983, 2.5899, 2.5704),
    2: (1.409, 2.4116, 0.3767, 2.5704),
}


def rows(d12, d15, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.3027, 1.883),  # 1
        (0.9703, 0.5098, None),
        (INF, 0.3609, 1.514),
        (INF, 0.0175, None),
        (INF, 0.2328, 1.51633),  # 5
        (INF, 0.5254, None),
        (-3.7253, 0.5239, 1.84666),
        (3.7253, 0.4482, 1.51742),
        (-1.5512, 0.0882, None),
        (2.5908, 0.5239, 1.51633),  # 10
        (-2.5908, 0.0255, None),
        (INF, d12, None),
        (-2.8644, 0.1746, 1.6968),
        (1.3271, 0.4191, 1.80518),
        (2.6298, d15, None),  # 15
        (INF, 0.7975, 1.72916),
        (-3.1159, 1.3849, None),
        (3.1159, 0.7975, 1.72916),
        (INF, 0.1946, None),
        (-8.6404, 0.291, 1.84666),  # 20
        (2.078, 1.2224, 1.6228),
        (-13.009, 0.1106, None),
        (INF, 0.2328, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433937B1/embodiment-10")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
