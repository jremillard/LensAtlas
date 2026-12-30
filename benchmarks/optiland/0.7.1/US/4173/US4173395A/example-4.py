"""Wide-angle lens, 9 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (232.77, 4.74, 1.6228),  # 1
    (79.985, 10.73, None),
    (240.46, 10.39, 1.62041),
    (-452.66, 6.98, None),
    (47.913, 4.29, 1.67003),  # 5
    (32.783, 13.68, None),
    (-265.06, 42.07, 1.60881),
    (-156.27, 0.18, None),
    (78.02, 4.85, 1.80518),
    (229.25, 5.97, None),  # 10
    (961.07, 25.0, 1.80518),
    (78.88, 4.4, None),
    (-148.96, 5.37, 1.816),
    (-52.33, 0.18, None),
    (-103.47, 4.47, 1.64769),  # 15
    (64.743, 11.09, 1.755),
    (-110.345, 129.59, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4173395A/example-4")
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
