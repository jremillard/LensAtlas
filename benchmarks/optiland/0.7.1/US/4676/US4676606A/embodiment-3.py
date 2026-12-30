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
DISTANCE = 4.9803  # of the object

ROWS = [  # radius, thickness, index
    (-16.589, 3.733, 1.6968),  # 1
    (-12.559, 5.447, None),
    (8.1, 5.632, 1.6968),
    (INF, 1.864, 1.71736),
    (5.4674, 9.899, None),  # 5
    (-3.474, 1.864, 1.71736),
    (INF, 5.632, 1.6968),
    (-8.1, 0.498, None),
    (-238.045, 2.987, 1.6968),
    (-19.919, 7.466, None),  # 10
    (19.919, 2.987, 1.6968),
    (238.045, 0.498, None),
    (8.1, 5.632, 1.6968),
    (INF, 1.864, 1.71736),
    (3.474, 9.899, None),  # 15
    (-5.4674, 1.864, 1.71736),
    (INF, 5.632, 1.6968),
    (-8.1, 5.447, None),
    (12.559, 3.733, 1.6968),
    (16.589, 4.9803, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4676606A/embodiment-3")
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
