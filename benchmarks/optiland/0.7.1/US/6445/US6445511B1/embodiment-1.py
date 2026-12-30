"""Telephoto lens, 9 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.3836, 0.05418, 1.497),  # 1
    (-5.4818, 0.00095, None),
    (0.2441, 0.06205, 1.497),
    (INF, 0.00668, None),
    (-8.0289, 0.01397, 1.65412),  # 5
    (0.4817, 0.0009, None),
    (0.1807, 0.02676, 1.834),
    (0.1369, 0.05243, None),
    (1.7567, 0.0243, 1.80518),
    (-1.004, 0.02013, 1.757),  # 10
    (0.3185, 0.10813, None),
    (INF, 0.02918, None),
    (-0.3967, 0.08341, 1.74),
    (-0.697, 0.06825, None),
    (0.8508, 0.0296, 1.8061),  # 15
    (0.3382, 0.04807, 1.755),
    (-0.8388, 0.43423, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6445511B1/embodiment-1")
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
