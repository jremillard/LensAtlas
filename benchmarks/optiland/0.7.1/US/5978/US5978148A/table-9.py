"""Collimating lens for a laser diode, f 6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 9  # not given in the patent
EPD = 0.3  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.51455),  # 1
    (INF, 2.43, None),
    (-4.318, 1.8, 1.69065),
    (-3.372, 0.1, None),
    (-25.326, 1.8, 1.69404),  # 5
    (-6.002, 4.38, None),
    (-183.086, 1.6, 1.9139),
    (9.821, 2.25, 1.61586),
    (-11.797, 100.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978148A/table-9")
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
