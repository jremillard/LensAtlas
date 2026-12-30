"""Telephoto lens, 10 elements, 1000 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (1944.442, 93.749, 1.4565),  # 1
    (-1644.7, 283.323, None),
    (2621.252, 87.499, 1.4565),
    (-842.841, 2.937, None),
    (-815.785, 37.499, 1.697),  # 5
    (-7785.324, 25.508, None),
    (-1200.218, 37.499, 1.697),
    (9621.081, 13.108, None),
    (814.132, 87.499, 1.4565),
    (-1982.644, 615.906, None),  # 10
    (INF, 261.114, None),
    (290.575, 49.999, 1.4565),
    (-509.072, 15.004, None),
    (-323.019, 25.0, 1.697),
    (-700.858, 19.621, None),  # 15
    (3240.492, 25.0, 1.697),
    (624.813, 12.77, None),
    (391.217, 49.999, 1.4565),
    (-305.38, 71.391, None),
    (-246.544, 25.0, 1.697),  # 20
    (380.407, 14.886, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4929071A/table-iii")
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
