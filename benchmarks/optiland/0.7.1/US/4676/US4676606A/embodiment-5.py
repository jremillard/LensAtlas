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
DISTANCE = 9.4556  # of the object

ROWS = [  # radius, thickness, index
    (INF, 3.843, 1.6968),  # 1
    (-11.657, 0.511, None),
    (19.494, 4.611, 1.6968),
    (-23.2315, 1.281, 1.5927),
    (5.245, 7.711, None),  # 5
    (-5.987, 1.383, 1.78472),
    (-27.5298, 4.918, 1.6968),
    (-10.0528, 2.586, None),
    (66.31, 3.459, 1.788),
    (-33.906, 10.256, None),  # 10
    (33.906, 3.459, 1.788),
    (-66.31, 2.586, None),
    (10.0528, 4.918, 1.6968),
    (27.5298, 1.383, 1.78472),
    (5.987, 7.711, None),  # 15
    (-5.245, 1.281, 1.5927),
    (23.2315, 4.611, 1.6968),
    (-19.494, 0.511, None),
    (11.657, 3.843, 1.6968),
    (INF, 9.4556, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4676606A/embodiment-5")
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
