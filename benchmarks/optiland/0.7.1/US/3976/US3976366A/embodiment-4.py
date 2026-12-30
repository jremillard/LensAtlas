"""Camera lens, 11 elements, 100 mm, f/3.5. Optiland 0.7.1.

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
    (345.61, 17.48, 1.6935),  # 1
    (381.0, 0.55, None),
    (202.12, 20.76, 1.64),
    (372.24, 0.55, None),
    (112.77, 8.2, 1.804),  # 5
    (51.04, 21.66, None),
    (94.28, 8.2, 1.804),
    (60.69, 11.11, None),
    (81.57, 5.46, 1.804),
    (54.67, 8.2, None),  # 10
    (115.82, 5.46, 1.804),
    (50.12, 61.12, 1.5927),
    (-74.21, 8.74, None),
    (-202.01, 37.76, 1.804),
    (-92.86, 5.46, 1.80518),  # 15
    (400.39, 3.28, None),
    (-232.64, 14.59, 1.618),
    (-75.14, 0.82, None),
    (-705.46, 15.57, 1.618),
    (-133.68, 202.144703, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3976366A/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
