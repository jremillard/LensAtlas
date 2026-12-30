"""Stereo endoscope with relay lenses, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.28  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.7682),  # 1
    (INF, 0.3, None),
    (2.8586, 1.0, 1.883),
    (0.7279, 0.466, None),
    (INF, 0.4, 1.883),  # 5
    (INF, 2.216, 1.883),
    (-2.9043, 0.3, None),
    (-5.6042, 0.4, 1.62004),
    (5.6154, 0.888, 1.788),
    (-3.6606, 0.3, None),  # 10
    (7.1344, 1.764, 1.618),
    (-1.7751, 0.597, 1.84666),
    (-2.5646, 0.302, None),
    (-2.1629, 0.4, 1.78472),
    (-4.7832, 0.4, 1.6968),  # 15
    (-3.9862, 7.5, None),
    (18.1763, 37.73, 1.51633),
    (-8.552, 6.67, 1.85026),
    (-23.4978, 0.3, None),
    (39.124, 1.0, 1.8061),  # 20
    (INF, 10.0, 1.51633),
    (INF, 1.0, 1.8061),
    (-39.124, 0.3, None),
    (23.4978, 6.67, 1.85026),
    (8.552, 37.73, 1.51633),  # 25
    (-18.1763, 10.0, None),
    (18.1763, 37.73, 1.51633),
    (-8.552, 6.67, 1.85026),
    (-23.4978, 0.3, None),
    (39.124, 1.0, 1.8061),  # 30
    (INF, 10.0, 1.51633),
    (INF, 1.0, 1.8061),
    (-39.124, 0.3, None),
    (23.4978, 6.67, 1.85026),
    (8.552, 37.73, 1.51633),  # 35
    (-18.1763, 10.0, None),
    (18.1763, 37.73, 1.51633),
    (-8.552, 6.67, 1.85026),
    (-23.4978, 0.3, None),
    (39.124, 1.0, 1.8061),  # 40
    (INF, 10.0, 1.51633),
    (INF, 1.0, 1.8061),
    (-39.124, 0.3, None),
    (23.4978, 6.67, 1.85026),
    (8.552, 37.73, 1.51633),  # 45
    (-18.1763, 15.0, None),
    (-15.9408, 7.0, 1.816),
    (-10.5614, 1.898, None),
    (20.0434, 1.0, 1.72916),
    (11.2226, 1.852, 1.7552),  # 50
    (8.3607, 6.099, None),
    (-24.1926, 3.535, 1.5927),
    (9.6335, 9.958, 1.618),
    (-27.0337, 0.3, None),
    (22.5105, 7.0, 1.72916),  # 55
    (317.0029, 102.172, None),  # 56
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6976956B2/embodiment-5")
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
out["image"] = focus(lens)
print(json.dumps(out))
