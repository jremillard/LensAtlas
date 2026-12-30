"""Camera lens, 10 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.7193, 0.0972, 1.6),  # 1
    (0.9414, 0.2754, None),
    (2.7507, 0.1441, 1.6727),
    (-6.7893, 0.07, None),
    (0.9556, 0.0959, 1.666),  # 5
    (0.494, 0.3309, None),
    (1.1975, 0.05872, 1.72),
    (4.8112, 0.056, None),
    (12.8403, 0.2003, 1.72),
    (-0.5629, 0.1612, 1.5569),  # 10
    (-2.1787, 0.1164, None),
    (-1.3579, 0.1097, 1.62),
    (-0.8693, 0.0861, None),
    (-0.7301, 0.1064, 1.8051),
    (2.3288, 0.0855, None),  # 15
    (-1.427, 0.1007, 1.757),
    (-0.7319, 0.0067, None),
    (3.6906, 0.18, 1.705),
    (-1.2175, 1.31, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3923369A/fig-3")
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
