"""Projection lens with a long space behind it, 142 mm, F/4.6, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (92.5, 5.3, 1.48749),  # 1
    (911.9, 0.2, None),
    (72.0, 3.2, 1.58913),
    (38.54, 5.5, None),
    (150.0, 3.0, 1.58913),  # 5
    (56.04, 27.0, None),
    (INF, 25.0, None),
    (82.5, 8.2, 1.62588),
    (-82.5, 2.3, 1.63854),
    (117.1, 50.0, None),  # 10
    (-115.0, 2.8, 1.69895),
    (189.0, 9.0, 1.48749),
    (-83.4, 0.2, None),
    (-265.0, 6.2, 1.48749),
    (-89.95, 0.2, None),  # 15
    (915.0, 6.0, 1.48749),
    (-138.3, 255.28, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798868A/embodiment-1")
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
