"""Wide-angle lens, 9 elements, 100 mm, f/3.5. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (402.74, 21.86, 1.72),  # 1
    (897.45, 0.55, None),
    (170.35, 8.2, 1.618),
    (74.51, 27.32, None),
    (132.12, 6.56, 1.713),  # 5
    (71.9, 16.39, None),
    (120.35, 5.46, 1.713),
    (62.65, 13.66, None),
    (218.55, 30.0, 1.5927),
    (-278.53, 0.82, None),  # 10
    (436.34, 56.01, 1.5927),
    (-99.36, 8.74, None),
    (-105.49, 40.77, 1.80518),
    (242.14, 2.73, None),
    (1535.19, 9.13, 1.618),  # 15
    (-95.99, 0.82, None),
    (-852.91, 15.57, 1.64),
    (-108.58, 202.192412, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3976366A/embodiment-2")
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
