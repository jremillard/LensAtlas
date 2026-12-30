"""Camera lens, 8 elements, 100.01 mm, f/2.8. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (228.41, 14.17, 1.67003),  # 1
    (716.89, 3.83, None),
    (130.24, 10.79, 1.6228),
    (41.64, 20.5, None),
    (662.32, 6.79, 1.63854),  # 5
    (69.67, 8.54, None),
    (103.13, 39.62, 1.7552),
    (-1377.49, 7.5, None),
    (150.6, 17.17, 1.6968),
    (-98.25, 33.25, 1.80518),  # 10
    (159.26, 6.37, None),
    (-319.04, 9.12, 1.72),
    (-75.6, 0.42, None),
    (-30915.97, 7.79, 1.6779),
    (-150.29, 156.76, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5790324A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
