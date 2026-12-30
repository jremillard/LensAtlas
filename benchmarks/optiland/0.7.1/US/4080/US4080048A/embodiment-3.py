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
DISTANCE = 97.594  # of the object

ROWS = [  # radius, thickness, index
    (55.016, 0.286, 1.72151),  # 1
    (-6.132, 0.066, None),
    (4.244, 0.198, 1.51633),
    (1.082, 4.873, None),
    (-3.728, 0.349, 1.63854),  # 5
    (-1.99, 0.193, None),
    (2.203, 0.848, 1.51633),
    (-2.151, 0.078, 1.80518),
    (7.315, 0.102, None),
    (2.189, 0.421, 1.72151),  # 10
    (7.598, 0.015, None),
    (1.555, 0.185, 1.80518),
    (0.849, 0.678, 1.6668),
    (2.906, 0.015, None),
    (1.353, 0.43, 1.7495),  # 15
    (0.905, 0.5233332, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4080048A/embodiment-3")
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
out["f_b"] = focal_length(build(ROWS[4:16]))
print(json.dumps(out))
