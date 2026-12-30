"""Camera lens, 13 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.284, 0.196, 1.6172),  # 1
    (8.018, 0.005, None),
    (2.026, 0.093, 1.79877),
    (0.98, 0.108, None),
    (1.181, 0.078, 1.79877),  # 5
    (0.858, 0.184, None),
    (1.934, 0.088, 1.74443),
    (1.121, 0.187, None),
    (271.649, 0.074, 1.79877),
    (1.074, 0.882, 1.58144),  # 10
    (-2.589, 0.005, None),
    (1.412, 0.064, 1.6968),
    (0.926, 0.103, None),
    (1.076, 0.309, 1.60562),
    (-10.455, 0.103, None),  # 15
    (-49.02, 0.24, 1.75692),
    (-1.287, 0.093, None),
    (-1.065, 0.534, 1.713),
    (-0.94, 0.039, 1.80518),
    (2.428, 0.078, None),  # 20
    (-11.176, 0.167, 1.713),
    (-1.181, 0.005, None),
    (6.029, 0.176, 1.60311),
    (-2.194, 1.931, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4348085A/embodiment-3")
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
