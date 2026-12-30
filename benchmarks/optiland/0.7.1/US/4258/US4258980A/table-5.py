"""Camera lens, 8 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.384, 0.201, 1.542),  # 1
    (13.791, 0.008, None),
    (1.354, 0.082, 1.697),
    (0.51, 0.32, None),
    (1.449, 0.061, 1.487),  # 5
    (0.543, 0.199, None),
    (1.042, 0.225, 1.705),
    (-6.649, 0.157, None),
    (-84.0, 0.225, 1.614),
    (-0.743, 0.062, None),  # 10
    (-0.727, 0.074, 1.805),
    (2.171, 0.066, None),
    (-3.165, 0.169, 1.618),
    (-0.721, 0.008, None),
    (6.386, 0.161, 1.64),  # 15
    (-1.353, 1.6, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4258980A/table-5")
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
