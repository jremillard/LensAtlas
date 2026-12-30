"""Ultra-high resolution reducing lens, 1/100, f/1.0, 9 elements. Optiland 0.7.1.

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
DISTANCE = 95.704  # of the object

ROWS = [  # radius, thickness, index
    (-13.168, 0.289, 1.72),  # 1
    (-5.556, 0.036, None),
    (1.422, 0.17, 1.51742),
    (1.189, 0.647, None),
    (2.686, 0.215, 1.51633),  # 5
    (1.48, 4.94, None),
    (-40.089, 0.838, 1.51633),
    (-1.34, 0.126, 1.80518),
    (-2.542, 0.104, None),
    (2.191, 0.37, 1.6516),  # 10
    (-13.79, 0.014, None),
    (1.503, 0.156, 1.80518),
    (1.201, 0.605, 1.6583),
    (2.731, 0.014, None),
    (1.214, 0.437, 1.7495),  # 15
    (0.749, 0.5155532, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4080048A/embodiment-2")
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
out["f_b"] = focal_length(build(ROWS[6:16]))
print(json.dumps(out))
