"""Relay lens chain for rigid endoscopes, second embodiment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ROWS = [  # radius, thickness, index
    (22.8851, 48.0, 1.6968),  # 1
    (-22.8851, 8.0, None),
    (22.8851, 48.0, 1.6968),
    (-22.8851, 4.0, None),
    (INF, 4.0, None),  # 5
    (22.8851, 48.0, 1.6968),
    (-22.8851, 8.0, None),
    (22.8851, 48.0, 1.6968),
    (-22.8851, 4.0, None),
    (INF, 4.0, None),  # 10
    (10.346, 2.0, 1.883),
    (4.3021, 42.0, 1.6516),
    (-7.5577, 1.0, 1.7552),
    (-16.7052, 0.5, None),
    (INF, 0.5, None),  # 15
    (16.7052, 1.0, 1.7552),
    (7.5577, 42.0, 1.6516),
    (-4.3021, 2.0, 1.883),
    (-10.346, 4.0, None),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6163401A/embodiment-2")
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
