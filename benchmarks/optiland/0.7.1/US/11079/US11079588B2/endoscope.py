"""Rigid endoscope, complete, 87 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.7, 1.769),  # 1
    (INF, 0.2, None),
    (4.245, 0.93, 1.8061),
    (1.011, 1.46, None),
    (INF, 5.25, 1.8061),  # 5
    (INF, 0.0, 1.8061),
    (INF, 10.01, 1.8061),
    (-6.225, 0.96, None),
    (-20.942, 1.34, 1.834),
    (15.378, 3.0, 1.497),  # 10
    (-7.897, 5.82, None),
    (22.118, 2.66, 1.84666),
    (6.545, 9.64, 1.497),
    (-14.451, 6.68, None),
    (INF, 6.03, None),  # 15
    (17.749, 27.45, 1.58913),
    (INF, 2.78, None),
    (21.527, 3.38, 1.43875),
    (-8.888, 0.8, 1.63387),
    (-8.671, 4.73, 1.80625),  # 20
    (-16.392, 3.69, None),
    (INF, 3.69, None),
    (16.392, 4.73, 1.80625),
    (8.671, 0.8, 1.63387),
    (8.888, 3.38, 1.43875),  # 25
    (-21.527, 2.78, None),
    (INF, 27.45, 1.58913),
    (-17.749, 6.03, None),
    (INF, 6.03, None),
    (17.749, 27.45, 1.58913),  # 30
    (INF, 2.78, None),
    (21.527, 3.38, 1.43875),
    (-8.888, 0.8, 1.63387),
    (-8.671, 4.73, 1.80625),
    (-16.392, 3.69, None),  # 35
    (INF, 3.69, None),
    (16.392, 4.73, 1.80625),
    (8.671, 0.8, 1.63387),
    (8.888, 3.38, 1.43875),
    (-21.527, 2.78, None),  # 40
    (INF, 27.45, 1.58913),
    (-17.749, 6.03, None),
    (INF, 6.03, None),
    (17.749, 27.45, 1.58913),
    (INF, 2.78, None),  # 45
    (21.527, 3.38, 1.43875),
    (-8.888, 0.8, 1.63387),
    (-8.671, 4.73, 1.80625),
    (-16.392, 3.69, None),
    (INF, 3.69, None),  # 50
    (16.392, 4.73, 1.80625),
    (8.671, 0.8, 1.63387),
    (8.888, 3.38, 1.43875),
    (-21.527, 2.78, None),
    (INF, 27.45, 1.58913),  # 55
    (-17.749, 6.03, None),
    (INF, 16.18, None),
    (33.647, 4.14, 1.43875),
    (-23.882, 2.17, None),
    (224.243, 1.49, 1.834),  # 60
    (13.762, 8.87, 1.58913),
    (-19.905, 5.36, None),
    (INF, 3.0, 1.76819),
    (INF, 10.5, None),  # 64
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US11079588B2/endoscope")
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
out["fOB"] = focal_length(build(ROWS[0:14]))
out["z1"] = None  # this program cannot calculate it
print(json.dumps(out))
