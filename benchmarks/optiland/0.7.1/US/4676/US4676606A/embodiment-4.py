"""Relay lens for a rigid endoscope, natural size. Optiland 0.7.1.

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
DISTANCE = 13.7277  # of the object

ROWS = [  # radius, thickness, index
    (31.769, 2.271, 1.6968),  # 1
    (-31.769, 0.786, None),
    (7.921, 5.842, 1.6968),
    (INF, 1.963, 1.74),
    (3.121, 4.399, None),  # 5
    (-3.121, 1.963, 1.74),
    (INF, 5.691, 1.6968),
    (-7.279, 1.212, None),
    (INF, 5.338, 1.6968),
    (-21.91, 6.807, None),  # 10
    (21.91, 5.338, 1.6968),
    (INF, 1.212, None),
    (7.279, 5.691, 1.6968),
    (INF, 1.963, 1.74),
    (3.121, 4.399, None),  # 15
    (-3.121, 1.963, 1.74),
    (INF, 5.842, 1.6968),
    (-7.921, 0.786, None),
    (31.769, 2.271, 1.6968),
    (-31.769, 13.7277, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4676606A/embodiment-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["f_half"] = focal_length(build(ROWS[10:20]))
print(json.dumps(out))
