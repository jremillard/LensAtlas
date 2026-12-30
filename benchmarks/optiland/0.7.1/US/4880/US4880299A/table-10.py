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
    (INF, 23.057, None),  # 1
    (-26.862, 2.444, 1.51508),
    (102.079, 9.0, None),
    (-117.212, 5.543, 1.51508),
    (-51.567, 0.401, None),  # 5
    (375.326, 5.73, 1.74969),
    (-51.644, 11.423, None),
    (62.379, 7.274, 1.74969),
    (195.408, 17.876, None),
    (63.504, 6.667, 1.74969),  # 10
    (209.685, 7.301, None),
    (INF, 3.5, 1.74969),
    (28.934, 2.0, None),
    (57.507, 3.556, 1.74969),
    (-261.844, 24.887206, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4880299A/table-10")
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
