"""Reproduction lens, 8 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (42.24, 9.628, 1.658),  # 1
    (86.542, 1.328, None),
    (29.19, 7.835, 1.651),
    (45.43, 0.332, None),
    (30.932, 2.656, 1.807),  # 5
    (17.784, 7.304, None),
    (63.751, 3.187, 1.498),
    (87.125, 8.765, None),
    (-75.216, 3.187, 1.498),
    (-68.547, 6.64, None),  # 10
    (-18.527, 2.656, 1.755),
    (-33.967, 7.038, 1.67),
    (-23.101, 1.328, None),
    (-103.892, 5.312, 1.678),
    (-43.949, 57.75574, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4057328A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f3"] = focal_length(build(ROWS[6:8]))
out["f4"] = focal_length(build(ROWS[8:10]))
print(json.dumps(out))
