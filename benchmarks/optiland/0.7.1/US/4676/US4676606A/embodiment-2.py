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
DISTANCE = 13.5589  # of the object

ROWS = [  # radius, thickness, index
    (-313.315, 0.565, 1.6968),  # 1
    (-14.584, 0.166, None),
    (11.667, 6.221, 1.6968),
    (-12.745, 1.866, 1.5927),
    (4.391, 5.416, None),  # 5
    (-3.994, 1.985, 1.78472),
    (-27.7571, 6.261, 1.6968),
    (-10.3197, 0.814, None),
    (-90.1319, 5.284, 1.788),
    (-17.155, 7.845, None),  # 10
    (17.155, 5.284, 1.788),
    (90.1319, 0.814, None),
    (10.3197, 6.261, 1.6968),
    (27.7571, 1.985, 1.78472),
    (3.994, 5.416, None),  # 15
    (-4.391, 1.866, 1.5927),
    (12.745, 6.221, 1.6968),
    (-11.667, 0.166, None),
    (14.584, 0.565, 1.6968),
    (313.315, 13.5589, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4676606A/embodiment-2")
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
