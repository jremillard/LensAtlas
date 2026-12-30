"""Rigid endoscope with five relay lenses and eyepiece, objective 1.155 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5, 1.8061),  # 1
    (0.733, 0.5, None),
    (INF, 2.6, 1.7859),
    (INF, 0.83, 1.8061),
    (-1.842, 0.2, None),  # 5
    (-14.765, 1.45, 1.67),
    (-1.018, 0.36, 1.7847),
    (-2.831, 1.16, None),
    (3.856, 6.0, 1.5163),
    (-3.856, 1.3, None),  # 10
    (INF, 24.0, 1.5163),
    (INF, 1.0, None),
    (8.084, 1.0, 1.6989),
    (3.399, 3.0, 1.589),
    (-13.78, 1.0, None),  # 15
    (INF, 24.0, 1.5163),
    (INF, 1.05, None),
    (10.105, 6.0, 1.5163),
    (-10.105, 1.4, None),
    (INF, 24.0, 1.5163),  # 20
    (INF, 1.39, None),
    (8.084, 1.0, 1.6989),
    (3.399, 3.0, 1.589),
    (-13.78, 1.0, None),
    (INF, 24.0, 1.5163),  # 25
    (INF, 1.05, None),
    (10.105, 6.0, 1.5163),
    (-10.105, 1.4, None),
    (INF, 24.0, 1.5163),
    (INF, 1.39, None),  # 30
    (8.084, 1.0, 1.6989),
    (3.399, 3.0, 1.589),
    (-13.78, 1.0, None),
    (INF, 24.0, 1.5163),
    (INF, 1.05, None),  # 35
    (10.105, 6.0, 1.5163),
    (-10.105, 1.4, None),
    (INF, 24.0, 1.5163),
    (INF, 1.39, None),
    (8.084, 1.0, 1.6989),  # 40
    (3.399, 3.0, 1.589),
    (-13.78, 1.0, None),
    (INF, 24.0, 1.5163),
    (INF, 1.05, None),
    (10.105, 6.0, 1.5163),  # 45
    (-10.105, 1.4, None),
    (INF, 24.0, 1.5163),
    (INF, 1.39, None),
    (8.084, 1.0, 1.6989),
    (3.399, 3.0, 1.589),  # 50
    (-13.78, 1.0, None),
    (INF, 16.18, 1.5163),
    (INF, 3.58, None),
    (-67.722, 1.0, 1.51633),
    (12.798, 15.33, None),  # 55
    (8.701, 0.8, 1.78472),
    (4.339, 2.6, 1.58904),
    (-12.162, 0.0, None),  # 58
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4025155A/embodiment")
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
out["f_a"] = focal_length(build(ROWS[0:53]))
out["f_b"] = focal_length(build(ROWS[53:58]))
print(json.dumps(out))
