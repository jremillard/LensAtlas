"""Ultra-high resolution reducing lens, 1/100, f/1.0, 10 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 96.646  # of the object

ROWS = [  # radius, thickness, index
    (7.249, 0.27, 1.72151),  # 1
    (-26.95, 0.014, None),
    (1.796, 0.191, 1.51633),
    (1.222, 0.681, None),
    (3.288, 0.219, 1.51633),  # 5
    (1.205, 3.935, None),
    (-8.568, 0.459, 1.63854),
    (-2.256, 0.239, None),
    (5.154, 0.846, 1.51633),
    (-1.687, 0.14, 1.80518),  # 10
    (66.631, 0.136, None),
    (2.022, 0.414, 1.72342),
    (-63.263, 0.016, None),
    (1.622, 0.158, 1.80518),
    (0.783, 0.652, 1.6668),  # 15
    (3.491, 0.016, None),
    (1.326, 0.42, 1.7495),
    (0.833, 0.533359, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4080048A/embodiment-4")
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
out["m"] = magnification(lens)
out["f_a"] = focal_length(build(ROWS[0:6]))
out["f_b"] = focal_length(build(ROWS[6:18]))
print(json.dumps(out))
