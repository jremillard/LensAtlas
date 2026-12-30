"""Endoscope objective, 7 elements, 1 mm, f/7.3. Optiland 0.7.1.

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
    (INF, 0.0982, 1.883),  # 1
    (0.4371, 0.0983, None),
    (INF, 0.0982, 1.51633),
    (INF, 0.0196, None),
    (1.3851, 0.157, 1.84666),  # 5
    (-1.9631, 0.0982, 1.51633),
    (63.9503, 0.4464, None),
    (INF, 0.002, None),
    (1.6143, 0.0982, 1.51633),
    (-0.578, 0.0982, 1.68893),  # 10
    (-0.7627, 0.0196, None),
    (1.5267, 0.157, 1.51633),
    (-0.7404, 0.1178, None),
    (-0.5354, 0.1178, 1.84666),
    (-2.5284, 0.0785, None),  # 15
    (INF, 0.5889, 1.51633),
    (INF, 1.6686, 1.68893),
    (INF, 0.2945, 1.51633),
    (INF, -0.175717, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-10")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
