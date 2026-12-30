"""Laser scanning lens, 7 elements, 50 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.6328  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 22.258, None),  # 1
    (-27.716, 2.444, 1.51508),
    (103.345, 9.0, None),
    (-65.055, 4.222, 1.51508),
    (-43.803, 0.333, None),  # 5
    (310.922, 5.556, 1.74969),
    (-56.436, 12.556, None),
    (63.645, 6.889, 1.74969),
    (-805.257, 16.289, None),
    (87.374, 6.667, 1.74969),  # 10
    (INF, 6.489, None),
    (-100.649, 2.333, 1.74969),
    (33.706, 2.556, None),
    (104.231, 3.556, 1.74969),
    (-79.194, 26.909801, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4880299A/table-9")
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
