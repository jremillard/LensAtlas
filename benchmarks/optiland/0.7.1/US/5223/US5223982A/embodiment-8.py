"""Endoscope objective, 3 elements, 0.965 mm, f/3.993. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.048  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3738, 1.883),  # 1
    (1.0287, 1.0469, None),
    (4.6383, 1.051, 1.883),
    (-6.1647, 0.6367, None),
    (3.255, 0.5606, 1.72916),  # 5
    (-2.2529, 0.0184, None),
    (INF, 0.6181, 1.52),
    (INF, 0.028, None),
    (INF, 0.3988, 1.52287),
    (INF, 0.7774, None),  # 10
    (INF, 0.997, 1.51633),
    (INF, -0.03962931, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5223982A/embodiment-8")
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
