"""Symmetric wide-angle copying lens, 140 mm F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-703.838, 2.5, 1.59551),  # 1
    (262.18, 0.2, None),
    (30.813, 7.0, 1.765),
    (57.694, 2.0, None),
    (39.169, 2.0, 1.683),  # 5
    (23.27, 3.0, None),
    (61.902, 3.1, 1.72),
    (109.469, 5.0, None),
    (INF, 5.0, None),
    (-109.469, 3.1, 1.72),  # 10
    (-61.902, 3.0, None),
    (-23.27, 2.0, 1.683),
    (-39.169, 2.0, None),
    (-57.694, 7.0, 1.765),
    (-30.813, 0.2, None),  # 15
    (-262.18, 2.5, 1.59551),
    (703.838, 256.523, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4981344A/example-8")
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
