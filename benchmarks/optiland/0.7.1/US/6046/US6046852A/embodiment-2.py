"""Camera lens, 11 elements, 470 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (252.985, 12.855, 1.4952),  # 1
    (-412.809, 0.402, None),
    (145.653, 14.863, 1.4952),
    (-2674.154, 2.41, None),
    (-903.13, 5.463, 1.651),  # 5
    (216.707, 134.974, None),
    (-145.734, 2.812, 1.65446),
    (-424.067, 1.607, None),
    (160.143, 4.178, 1.6968),
    (1028.521, 3.214, None),  # 10
    (-874.378, 4.82, 1.67339),
    (-88.133, 2.491, 1.58913),
    (INF, 2.812, None),
    (-1716.385, 2.41, 1.781),
    (84.092, 1.5, None),  # 15
    (56.872, 5.0, 1.4914),
    (71.858, 3.5, None),
    (93.14, 2.0, 1.4914),
    (70.119, 11.085, None),
    (-856.898, 4.017, 1.618),  # 20
    (-101.065, 19.282, None),
    (INF, 44.212, None),
    (INF, 1.446, 1.5168),
    (INF, 101.0599, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6046852A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
