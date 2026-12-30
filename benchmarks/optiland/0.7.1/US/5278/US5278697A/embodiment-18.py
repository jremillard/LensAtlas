"""Zoom copying lens, 201 to 212 mm F/6.3, magnification 0.64 to 1.414. Optiland 0.7.1.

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
    1: (2.023, 16.191, 16.191, 2.023, 455.562),
    2: (0.538, 17.676, 17.676, 0.538, 383.12),
    3: (3.0, 15.214, 15.214, 3.0, 290.577),
}


def rows(d2, d6, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-110.25, 2.0, 1.6545),  # 1
        (-722.05, d2, None),
        (129.63, 8.23, 1.67),
        (-180.06, 0.3, None),
        (42.48, 12.27, 1.5814),  # 5
        (34.04, d6, None),
        (INF, d7, None),
        (-34.04, 12.27, 1.5814),
        (-42.48, 0.3, None),
        (180.06, 8.23, 1.67),  # 10
        (-129.63, d11, None),
        (722.05, 2.0, 1.6545),
        (110.25, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5278697A/embodiment-18")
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
