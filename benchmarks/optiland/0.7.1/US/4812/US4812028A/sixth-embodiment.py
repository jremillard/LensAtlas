"""Reducing lens with 7 mirrors and equal centers, 2.25 times, study. Optiland 0.7.1.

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
DISTANCE = 74.5  # of the object

ROWS = [  # radius, thickness, index
    (-74.5, 30.5, 1.5),  # 1
    (-105.0, 167.0, None),
    (-272.0, -167.0, "mirror"),
    (-105.0, -15.0, 1.5),
    (-90.0, 15.0, "mirror"),  # 5
    (-105.0, 167.0, None),
    (-272.0, -167.0, "mirror"),
    (-105.0, -15.0, 1.5),
    (-90.0, -180.0, None),
    (90.0, -15.0, 1.5),  # 10
    (105.0, -93.947, None),
    (198.947, 93.947, "mirror"),
    (105.0, 15.0, 1.5),
    (90.0, -15.0, "mirror"),
    (105.0, -93.947, None),  # 15
    (198.947, 93.947, "mirror"),
    (105.0, 105.0, 1.5),
    (INF, 40.0, None),
    (-40.0, 10.0, 1.5),
    (-50.0, 100.0, None),  # 20
    (-150.0, -100.0, "mirror"),
    (-50.0, -50.0, 1.5),
    (INF, 0.0, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4812028A/sixth-embodiment")
    lens.surfaces.add(index=0, thickness=distance)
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
