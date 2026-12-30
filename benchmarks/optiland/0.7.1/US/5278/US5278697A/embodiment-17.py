"""Zoom copying lens, 201 to 212 mm F/5.6, magnification 0.64 to 1.414. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d7, d11, d13
    1: (2.058, 16.156, 16.165, 2.058, 456.658),
    2: (0.628, 17.586, 17.586, 0.628, 384.155),
    3: (3.0, 15.214, 15.214, 3.0, 291.518),
}


def rows(d2, d6, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-108.03, 2.0, 1.7006),  # 1
        (-532.9, d2, None),
        (143.96, 8.23, 1.708),
        (-176.01, 0.3, None),
        (44.34, 12.27, 1.5814),  # 5
        (35.73, d6, None),
        (INF, d7, None),
        (-35.73, 12.27, 1.5814),
        (-44.34, 0.3, None),
        (176.01, 8.23, 1.708),  # 10
        (-143.96, d11, None),
        (532.9, 2.0, 1.7006),
        (108.03, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5278697A/embodiment-17")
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
out["f_first"] = focal_length(build(table[0:2]))
out["f_front"] = focal_length(build(table[2:6]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
