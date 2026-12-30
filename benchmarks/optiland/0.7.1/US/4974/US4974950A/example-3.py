"""Camera lens, 9 elements, 300 mm, f/5.6. Optiland 0.7.1.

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
    (104.54, 6.0, 1.67),  # 1
    (-1706.0, 0.79, None),
    (-359.39, 6.0, 1.67),
    (-141.69, 0.0, None),
    (-141.69, 4.0, 1.5927),  # 5
    (319.72, 93.74, None),
    (74.74, 4.0, 1.5927),
    (-84.04, 1.02, None),
    (-78.63, 2.7, 1.883),
    (-117.15, 0.03, None),  # 10
    (-230.86, 2.7, 1.883),
    (76.77, 47.45, None),
    (-74.53, 2.5, 1.5927),
    (47.74, 1.06, None),
    (56.19, 3.5, 1.883),  # 15
    (-207.17, 0.09, None),
    (85.55, 3.0, 1.883),
    (115.07, 129.559289, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4974950A/example-3")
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
