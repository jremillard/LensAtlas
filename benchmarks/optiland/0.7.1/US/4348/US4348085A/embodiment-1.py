"""Camera lens, 15 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.431, 0.27, 1.50137),  # 1
    (10.292, 0.005, None),
    (2.005, 0.074, 1.78797),
    (0.897, 0.181, None),
    (1.313, 0.074, 1.78797),  # 5
    (0.875, 0.172, None),
    (1.792, 0.074, 1.7481),
    (1.141, 0.196, None),
    (-6.042, 0.064, 1.80411),
    (3.5, 0.191, 1.59507),  # 10
    (-2.714, 0.005, None),
    (7.37, 0.382, 1.75692),
    (-3.922, 0.282, 1.7481),
    (-36.208, 0.005, None),
    (2.208, 0.054, 1.6968),  # 15
    (1.137, 0.108, None),
    (1.127, 0.333, 1.6228),
    (-1.843, 0.181, None),
    (-3.824, 0.157, 1.72342),
    (-1.172, 0.075, None),  # 20
    (-0.877, 0.346, 1.713),
    (-0.809, 0.228, 1.79504),
    (2.76, 0.076, None),
    (-8.761, 0.186, 1.79668),
    (-1.186, 0.005, None),  # 25
    (3.257, 0.221, 1.50032),
    (-2.499, 1.843176, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4348085A/embodiment-1")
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
