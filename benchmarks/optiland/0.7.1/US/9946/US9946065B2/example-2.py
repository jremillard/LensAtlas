"""Zoom lens, 15 elements, 392.56 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (190.96, 17.38, 1.69895),  # 1
    (-1492.233, 31.98, None),
    (105.767, 23.0, 1.43387),
    (-356.27, 0.56, None),
    (-347.207, 3.8, 1.84663),  # 5
    (171.051, 10.0, None),
    (84.012, 13.51, 1.43387),
    (851.312, 1.0, None),
    (80.569, 6.0, 1.48749),
    (50.449, 25.36, None),  # 10
    (-665.467, 6.73, 1.92286),
    (-79.718, 2.6, 1.86162),
    (111.114, 67.19, None),
    (INF, 9.99, None),
    (62.348, 5.7, 1.74907),  # 15
    (-1399.449, 2.05, 1.82713),
    (622.463, 10.18, None),
    (89.922, 2.95, 1.89579),
    (-2748.718, 1.71, 1.6695),
    (44.216, 3.84, None),  # 20
    (-195.875, 1.63, 1.90143),
    (61.833, 10.63, None),
    (80.848, 5.06, 1.56201),
    (-383.086, 20.0, None),
    (109.336, 9.34, 1.74606),  # 25
    (-55.686, 1.91, 1.90273),
    (-368.285, 8.97, None),
    (INF, 2.2, 1.51633),
    (INF, 64.0, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9946065B2/example-2")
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[26:-1])
print(json.dumps(out))
