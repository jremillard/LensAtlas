"""Enlarging lens, 7 elements, 44.69 mm, f/4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (58.2268, 2.478, 1.517),  # 1
    (15.4914, 3.0, None),
    (20.9492, 4.063, 1.735),
    (78.3486, 0.2, None),
    (17.5736, 2.0, 1.613),  # 5
    (8.4996, 3.45, 1.62),
    (13.7542, 3.505, None),
    (INF, 2.075, None),
    (-14.5565, 1.009, 1.613),
    (15.8029, 4.579, 1.62),  # 10
    (-15.8029, 0.211, None),
    (81.67, 2.502, 1.62),
    (-52.5273, 44.93, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5724191A/table-1")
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
