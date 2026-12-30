"""Zoom lens, 7 elements, 39.1 to 67.9 mm, f/3.6 to 6.3. Optiland 0.7.1.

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

POSITIONS = {  # d8, d12, d14
    1: (10.904, 1.949, 9.723062),
    2: (5.091, 18.038, 9.711449),
    3: (0.678, 39.23, 9.687687),
}


def rows(d8, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (12.383, 2.6, 1.8061),  # 1
        (63.955, 0.62, None),
        (-59.202, 0.8, 1.71736),
        (11.532, 3.35, None),
        (-28.176, 2.0, 1.497),  # 5
        (-22.943, 0.15, None),
        (25.971, 2.65, 1.497),
        (-20.95, d8, None),
        (-28.283, 3.1, 1.53172),
        (-14.514, 2.81, None),  # 10
        (-12.657, 1.45, 1.62041),
        (-1442.38, d12, None),
        (-738.79, 4.5, 1.6968),
        (-60.904, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854683A/example-6")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
