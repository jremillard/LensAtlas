"""US4027951A/example-iii: microscope objective, 9 elements, 108.68 mm, NA 0.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.52062

ROWS = [  # radius, thickness, index
    (24.419, 2.2, 1.50032),  # 1
    (-25.3, 0.8, 1.67163),
    (-51.0, 0.2, None),
    (17.335, 2.1, 1.58894),
    (-27.84, 0.8, 1.7495),  # 5
    (110.0, 15.2, None),
    (27.0, 1.0, 1.74443),
    (5.03, 7.8, None),
    (-5.72, 0.8, 1.74443),
    (8.0, 2.4, 1.76182),  # 10
    (-27.0, 8.8, None),
    (-24.0, 1.7, 1.62004),
    (-17.0, 0.2, None),
    (-74.0, 2.9, 1.713),
    (-16.3, 2.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4027951A/example-iii")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
