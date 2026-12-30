"""Camera lens, 9 elements, 1 mm, f/2.8. Optiland 0.7.1.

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
    (1.53019, 0.12, 1.60717),  # 1
    (3.407, 0.01, None),
    (0.55556, 0.05, 1.6935),
    (0.37037, 0.18, None),
    (1.35156, 0.04, 1.6935),  # 5
    (0.4929, 0.16, None),
    (-3.33333, 0.2, 1.64769),
    (-2.0, 0.01, None),
    (1.1921, 0.24, 1.72825),
    (-4.52667, 0.11, None),  # 10
    (-1.96067, 0.05, 1.76182),
    (0.66973, 0.12, 1.77252),
    (1.60718, 0.06, None),
    (-1.92023, 0.1, 1.62041),
    (-0.65381, 0.01, None),  # 15
    (8.31732, 0.14, 1.51633),
    (-0.80733, 1.56, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958865A/table-1")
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
