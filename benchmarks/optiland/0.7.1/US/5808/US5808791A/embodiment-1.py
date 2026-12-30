"""Microscope relay lens, magnification 1, by Olympus. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 17.7569  # of the object

ROWS = [  # radius, thickness, index
    (80.631, 5.2, 1.60311),  # 1
    (-33.574, 2.7, 1.80518),
    (-86.478, 7.5, None),
    (20.316, 7.11, 1.744),
    (130.487, 2.97, 1.741),  # 5
    (14.935, 107.09, None),
    (-172.563, 3.24, 1.50847),
    (38.325, 5.72, None),
    (51.848, 7.51, 1.456),
    (-27.45, 3.04, 1.50847),  # 10
    (-39.564, 35.1631, None),
    (54.9349, 3.0, 1.48749),
    (278.88, 0.3359, None),
    (32.9209, 6.0, 1.72342),
    (-90.9349, 2.6, 1.7185),  # 15
    (25.9272, 150.5374, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5808791A/embodiment-1")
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
