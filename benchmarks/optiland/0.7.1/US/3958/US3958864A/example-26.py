"""Camera lens, 9 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.67255, 0.057943, 1.60361),  # 1
    (0.67067, 0.365043, None),
    (-1.64866, 0.148721, 1.62004),
    (-1.32856, 0.042492, None),
    (2.13602, 0.049252, 1.744),  # 5
    (0.66107, 0.303236, None),
    (1.22743, 0.083052, 1.744),
    (-66.53817, 0.090778, None),
    (1.03274, 0.461615, 1.6779),
    (-1.23632, 0.094641, None),  # 10
    (-0.80282, 0.066635, 1.48749),
    (0.99622, 0.048286, None),
    (-8.26213, 0.036697, 1.80518),
    (0.66586, 0.129407, 1.51009),
    (-0.75255, 0.001931, None),  # 15
    (-32.41925, 0.065669, 1.6779),
    (-1.42766, 1.3481, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-26")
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
