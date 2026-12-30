"""Telephoto lens, 10 elements, 1000 mm, f/8. Optiland 0.7.1.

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
    (INF, 6.8, 1.51633),  # 1
    (-599.196, 0.85, None),
    (644.179, 14.46, 1.497),
    (-293.495, 20.49, None),
    (-241.622, 5.43, 1.7859),  # 5
    (1937.929, 0.44, None),
    (239.196, 14.46, 1.497),
    (-803.059, 209.98, None),
    (106.229, 6.8, 1.58144),
    (344.279, 0.82, None),  # 10
    (268.06, 2.55, 1.883),
    (106.946, 32.68, None),
    (90.794, 3.4, 1.7552),
    (132.467, 2.55, 1.713),
    (71.492, 8.54, None),  # 15
    (325.624, 3.4, 1.7552),
    (-2510.332, 2.55, 1.713),
    (135.31, 254.145623, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4468099A/example-2")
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
