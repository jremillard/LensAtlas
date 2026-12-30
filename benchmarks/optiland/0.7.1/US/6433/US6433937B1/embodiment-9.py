"""Endoscope objective, 12 elements, 1 to 2.044 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d9, d13, d22
    1: (10.0, 0.1463, 2.52, 2.89),
    2: (1.5, 2.3, 0.3664, 2.89),
}


def rows(d9, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.3043, 1.883),  # 1
        (0.9931, 0.4974, None),
        (INF, 0.3628, 1.514),
        (INF, 0.6987, None),
        (-3.989, 0.2926, 1.84666),  # 5
        (3.989, 0.5969, 1.51633),
        (-1.4818, 0.2048, None),
        (3.7958, 0.4974, 1.6968),
        (-3.7958, d9, None),
        (INF, 0.1364, None),  # 10
        (-2.8799, 0.1756, 1.6968),
        (1.3343, 0.4214, 1.80518),
        (2.6441, d13, None),
        (INF, 0.8018, 1.72916),
        (-3.1328, 0.117, None),  # 15
        (3.1328, 0.8018, 1.72916),
        (INF, 0.1908, None),
        (-8.6872, 0.2926, 1.84666),
        (2.0893, 1.229, 1.6223),
        (-13.0794, 0.1112, None),  # 20
        (INF, 0.2341, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433937B1/embodiment-9")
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
