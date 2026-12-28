"""US4027951A/example-ii: microscope objective, 7 elements, 74.718 mm, NA 0.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 11.9549

ROWS = [  # radius, thickness, index
    (26.584, 3.3, 1.50032),  # 1
    (-21.0, 1.4, 1.71736),
    (-70.1, 0.3, None),
    (16.559, 3.5, 1.58894),
    (53.1, 14.5, None),  # 5
    (20.8, 2.0, 1.7495),
    (7.956, 4.0, None),
    (-4.62, 0.8, 1.51823),
    (21.2, 2.5, 1.76182),
    (-18.1, 10.0, None),  # 10
    (95.5, 2.5, 1.65128),
    (-17.0, 4.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4027951A/example-ii")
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
