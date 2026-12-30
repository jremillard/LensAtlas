"""Camera lens, 7 elements, 28.9 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (12.422, 1.5, 1.53172),  # 1
    (8.919, 3.37, None),
    (12.829, 3.87, 1.84042),
    (-1726.972, 1.0, 1.64831),
    (12.785, 4.0, None),  # 5
    (51.931, 2.5, 1.816),
    (-17.04, 1.0, 1.6175),
    (54.857, 1.31, None),
    (-21.73, 2.95, 1.79668),
    (-10.479, 0.8, None),  # 10
    (-8.874, 1.5, 1.59507),
    (-13.78, 20.96, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528428A/embodiment-3")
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
