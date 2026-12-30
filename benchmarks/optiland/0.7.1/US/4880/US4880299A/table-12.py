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
    (INF, 20.176, None),  # 1
    (-40.25, 2.498, 1.51508),
    (53.272, 10.296, None),
    (123.449, 5.153, 1.74969),
    (-72.065, 15.676, None),  # 5
    (69.492, 11.147, 1.74969),
    (-398.267, 21.18, None),
    (129.717, 5.45, 1.74969),
    (-227.55, 2.402, None),
    (56.615, 8.334, 1.74969),  # 10
    (-2234.934, 2.3, None),
    (-62.389, 2.913, 1.74969),
    (32.672, 4.948, None),
    (65.931, 3.657, 1.74969),
    (667.179, 19.951573, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4880299A/table-12")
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
