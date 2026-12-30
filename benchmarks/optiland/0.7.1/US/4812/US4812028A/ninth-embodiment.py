"""Reducing lens with 4 mirrors and equal centers, 7.6 times, study. Optiland 0.7.1.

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
DISTANCE = 50.0  # of the object
OBJECT_INDEX = 1.5

ROWS = [  # radius, thickness, index
    (-30.0, 145.0, None),  # 1
    (-220.0, -148.33, "mirror"),
    (-71.667, -5.0, 1.5),
    (-40.0, -100.0, None),
    (INF, -220.0, 1.5),  # 5
    (220.0, -270.0, None),
    (490.0, 270.0, "mirror"),
    (220.0, -335.58, "mirror"),
    (555.58, 335.58, "mirror"),
    (220.0, 20.0, 1.5),  # 10
    (120.0, 300.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4812028A/ninth-embodiment")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
