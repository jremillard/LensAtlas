"""Ultra-high resolution reducing lens, 1/100, f/1.0, 8 elements. Optiland 0.7.1.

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
DISTANCE = 97.238  # of the object

ROWS = [  # radius, thickness, index
    (32.351, 0.265, 1.56873),  # 1
    (-6.734, 0.096, None),
    (4.114, 0.235, 1.51742),
    (1.23, 5.361, None),
    (3.362, 0.867, 1.51633),  # 5
    (-2.197, 0.096, 1.80518),
    (-3.988, 0.132, None),
    (2.493, 0.389, 1.56873),
    (21.991, 0.015, None),
    (1.72, 0.188, 1.80518),  # 10
    (0.848, 0.74, 1.6668),
    (2.561, 0.015, None),
    (1.222, 0.54, 1.7552),
    (0.818, 0.523015, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4080048A/embodiment-1")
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
out["f_a"] = focal_length(build(ROWS[0:4]))
out["f_b"] = focal_length(build(ROWS[4:14]))
print(json.dumps(out))
