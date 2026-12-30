"""Projection lens for three liquid crystal panels with a long space behind it, 48 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3741.2176  # of the object

ROWS = [  # radius, thickness, index
    (181.319, 7.6, 1.65844),  # 1
    (-328.961, 0.4, None),
    (142.765, 3.1, 1.51633),
    (39.464, 15.06, None),
    (-59.196, 2.5, 1.51633),  # 5
    (59.195, 9.41, None),
    (88.26, 4.2, 1.7725),
    (309.936, 16.6, None),
    (127.654, 5.45, 1.834),
    (-267.434, 12.0, None),  # 10
    (148.475, 8.7, 1.7725),
    (-43.472, 2.0, 1.84666),
    (-131.053, 19.93, None),
    (-54.398, 2.0, 1.48749),
    (54.398, 3.2, 1.80518),  # 15
    (65.494, 12.06, None),
    (-284.615, 13.95, 1.6968),
    (-28.685, 2.6, 1.80518),
    (-60.708, 0.25, None),
    (-1068.057, 4.6, 1.65844),  # 20
    (-138.408, 3.05, None),
    (106.584, 8.65, 1.65844),
    (-264.695, 5.0, None),
    (INF, 45.0, 1.51633),
    (INF, 15.193, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344929B1/projection-lens")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
