"""Microscope relay lens, magnification 1, by Olympus. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 20.9313  # of the object

ROWS = [  # radius, thickness, index
    (115.6537, 5.2, 1.60311),  # 1
    (-40.875, 2.7, 1.80518),
    (-132.1773, 2.06, None),
    (20.5389, 7.11, 1.744),
    (-239.3961, 2.97, 1.741),  # 5
    (15.3642, 109.996, None),
    (-379.9577, 3.24, 1.50847),
    (38.1733, 3.5841, None),
    (44.4761, 7.51, 1.456),
    (-34.2314, 3.04, 1.50847),  # 10
    (-46.6517, 65.0, None),
    (54.9349, 3.0, 1.48749),
    (278.88, 0.3359, None),
    (32.9209, 6.0, 1.72342),
    (-90.9349, 2.6, 1.7185),  # 15
    (25.9272, 151.5231, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5808791A/embodiment-2")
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
out["magnification"] = magnification(lens)
out["f_pupil_relay"] = focal_length(build(ROWS[0:6]))
out["f_image_relay_1"] = focal_length(build(ROWS[6:11]))
out["f_image_relay_2"] = focal_length(build(ROWS[11:16]))
print(json.dumps(out))
