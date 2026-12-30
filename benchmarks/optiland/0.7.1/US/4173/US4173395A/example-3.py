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
    (337.75, 4.73, 1.6228),  # 1
    (84.69, 9.82, None),
    (205.1, 10.79, 1.62041),
    (-474.77, 8.93, None),
    (60.119, 4.29, 1.67003),  # 5
    (37.498, 12.95, None),
    (-436.1, 59.36, 1.60311),
    (-147.118, 0.18, None),
    (76.025, 5.98, 1.80518),
    (262.36, 9.54, None),  # 10
    (2040.42, 14.82, 1.80518),
    (74.47, 4.39, None),
    (-112.54, 4.2, 1.7725),
    (-58.937, 0.18, None),
    (-152.35, 4.46, 1.64769),  # 15
    (68.328, 11.43, 1.726),
    (-91.502, 135.94, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4173395A/example-3")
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
