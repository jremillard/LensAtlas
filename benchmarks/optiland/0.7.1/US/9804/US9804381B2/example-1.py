"""Oblique-viewing endoscope objective, 4 elements, 0.6187 mm, f/6.375. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.031  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2907, 1.88815),  # 1
    (0.6463, 0.3101, None),
    (INF, 2.2674, 1.88815),
    (INF, 0.1453, None),
    (INF, 0.126, None),  # 5
    (1.9264, 0.5136, 1.81078),
    (-1.9264, 0.1744, None),
    (2.2926, 0.6395, 1.51977),
    (-0.814, 0.2907, 1.93429),
    (-3.7607, 0.2326, None),  # 10
    (INF, 0.3876, 1.523),
    (INF, 0.3886, None),
    (INF, 0.3198, 1.51825),
    (INF, 0.0097, 1.515),
    (INF, 0.3876, 1.507),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9804381B2/example-1")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
