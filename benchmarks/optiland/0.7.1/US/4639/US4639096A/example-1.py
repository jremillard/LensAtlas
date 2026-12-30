"""Zoom lens, 14 elements, 100 to 300 mm, f/5.3 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d16, d24
    1: (1.28, 36.91, 19.46, 85.849972),
    2: (28.98, 20.42, 27.69, 85.181406),
    3: (56.69, 3.92, 2.28, 118.157913),
}


def rows(d5, d11, d16, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (79.88, 3.0, 1.80518),  # 1
        (58.28, 6.0, 1.48749),
        (120.21, 0.2, None),
        (76.71, 5.5, 1.48749),
        (-968.74, d5, None),  # 5
        (-87.77, 2.4, 1.84666),
        (-48.21, 1.0, 1.6968),
        (92.49, 2.97, None),
        (-74.47, 2.1, 1.80518),
        (-37.9, 1.0, 1.7725),  # 10
        (2093.9, d11, None),
        (890.34, 5.3, 1.497),
        (-29.58, 2.4, 1.84666),
        (-41.36, 0.1, None),
        (90.0, 3.3, 1.48749),  # 15
        (-122.55, d16, None),
        (-39.46, 2.5, 1.61405),
        (-197.33, 14.9, None),
        (-402.2, 4.0, 1.7725),
        (-49.56, 25.81, None),  # 20
        (-31.89, 2.0, 1.7725),
        (-36.55, 0.1, None),
        (224.31, 4.0, 1.63636),
        (74.0, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4639096A/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
