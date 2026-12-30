"""Telephoto lens, 12 elements, 131.1 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (131.189, 10.84, 1.48749),  # 1
    (-264.579, 0.9, None),
    (53.91, 9.8, 1.497),
    (260.718, 3.2, None),
    (-623.694, 3.8, 1.834),  # 5
    (105.942, 2.53, None),
    (63.907, 8.04, 1.497),
    (-609.143, 0.2, None),
    (27.722, 3.23, 1.71736),
    (23.809, 12.3, None),  # 10
    (INF, 3.97, None),
    (-1002.29, 5.0, 1.84666),
    (-65.695, 1.78, 1.71999),
    (39.69, 21.66, None),
    (-34.937, 2.72, 1.74077),  # 15
    (130.139, 8.68, 1.7725),
    (-43.302, 0.5, None),
    (97.41, 5.67, 1.834),
    (-205.341, 15.0, None),
    (45.104, 2.0, 1.91082),  # 20
    (29.184, 4.64, 1.5927),
    (51.116, 33.12, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10551599B2/embodiment-8")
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
