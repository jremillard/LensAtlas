"""Lens with several focus positions, 9 elements, 121.01 to 121.99 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d16, d18
    1: (16.7, 3.49, 59.0),
    2: (1.13, 6.07, 71.99),
}


def rows(d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (65.976, 4.93, 1.72916),  # 1
        (132.426, 0.1, None),
        (48.289, 4.58, 1.5924),
        (72.725, 5.18, None),
        (115.905, 2.0, 1.60342),  # 5
        (41.161, 18.52, None),
        (42.313, 5.02, 1.5924),
        (205.089, 5.53, None),
        (-75.554, 1.5, 1.57501),
        (45.706, 3.43, None),  # 10
        (242.531, 1.5, 1.6668),
        (60.378, 0.3, None),
        (56.943, 8.56, 1.804),
        (-68.338, d14, None),
        (-57.071, 4.44, 1.80518),  # 15
        (-35.823, d16, None),
        (-32.819, 1.7, 1.69895),
        (-74.319, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-10")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
