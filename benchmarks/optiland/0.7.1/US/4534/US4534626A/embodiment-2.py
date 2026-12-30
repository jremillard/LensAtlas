"""Telephoto lens, 11 elements, 100 mm. Optiland 0.7.1.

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
    (59.8879, 8.6593, 1.4565),  # 1
    (-251.3768, 0.2021, None),
    (44.1635, 6.8041, 1.497),
    (233.0781, 3.0103, None),
    (-862.4809, 2.8866, 1.65412),  # 5
    (34.9286, 2.8866, None),
    (42.233, 5.6082, 1.618),
    (1869.8698, 13.454, None),
    (-78.7197, 3.5052, 1.734),
    (-41.0364, 2.0619, 1.4645),  # 10
    (57.4054, 5.287, None),
    (-396.6589, 3.299, 1.74077),
    (-45.4103, 1.6495, 1.50847),
    (26.7992, 17.882, None),
    (49.1045, 3.0923, 1.7725),  # 15
    (-46.2095, 1.2371, None),
    (-43.3235, 1.2371, 1.64769),
    (28.8379, 2.7629, 1.6779),
    (-317.9854, 1.6495, None),
    (INF, 1.0309, 1.51633),  # 20
    (INF, 30.99634, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4534626A/embodiment-2")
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
out["f_b"] = None  # this program cannot calculate it
out["f_c"] = None  # this program cannot calculate it
print(json.dumps(out))
