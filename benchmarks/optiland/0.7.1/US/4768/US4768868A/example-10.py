"""Converter lens, 4 elements, -70.459 mm. Optiland 0.7.1.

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
DISTANCE = -31.934  # of the object

ROWS = [  # radius, thickness, index
    (142.03, 3.5, 1.54814),  # 1
    (-17.417, 0.75, None),
    (-20.705, 1.2, 1.84042),
    (-88.185, 1.43, None),
    (-18.34, 1.0, 1.84042),  # 5
    (INF, 2.6, 1.68893),
    (-29.039, 41.785, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4768868A/example-10")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
out["f_group_1"] = focal_length(build(ROWS[0:2]))
out["f_group_2"] = focal_length(build(ROWS[2:4]))
out["f_group_3"] = focal_length(build(ROWS[4:7]))
print(json.dumps(out))
