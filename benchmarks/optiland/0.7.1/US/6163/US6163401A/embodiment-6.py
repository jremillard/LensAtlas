"""Relay lens chain for rigid endoscopes, sixth embodiment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 2.0  # of the object

ROWS = [  # radius, thickness, index
    (11.942, 26.01, 1.62004),  # 1
    (INF, 2.3343, None),
    (18.2085, 3.0, 1.883),
    (-18.2085, 2.3343, None),
    (INF, 26.01, 1.62004),  # 5
    (-11.942, 2.0, None),
    (INF, 2.0, None),
    (11.942, 26.01, 1.62004),
    (INF, 2.3343, None),
    (18.2085, 3.0, 1.883),  # 10
    (-18.2085, 2.3343, None),
    (INF, 26.01, 1.62004),
    (-11.942, 2.0, None),
    (INF, 2.0, None),
    (11.942, 26.01, 1.62004),  # 15
    (INF, 2.3343, None),
    (18.2085, 3.0, 1.883),
    (-18.2085, 2.3343, None),
    (INF, 26.01, 1.62004),
    (-11.942, 2.0, None),  # 20
    (INF, 2.0, None),
    (11.942, 26.01, 1.62004),
    (INF, 2.3343, None),
    (18.2085, 3.0, 1.883),
    (-18.2085, 2.3343, None),  # 25
    (INF, 26.01, 1.62004),
    (-11.942, 2.0, None),
    (INF, 2.0, None),
    (11.942, 26.01, 1.62004),
    (INF, 2.5, 1.6968),  # 30
    (-3.0905, 1.0, 1.80518),
    (-9.8439, 1.1288, None),
    (INF, 1.1288, None),
    (9.8439, 1.0, 1.80518),
    (3.0905, 2.5, 1.6968),  # 35
    (INF, 26.01, 1.62004),
    (-11.942, 2.0, None),
    (INF, 0.0, None),  # 38
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6163401A/embodiment-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
