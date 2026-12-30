"""Camera lens, 9 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.8408, 0.05593, 1.623),  # 1
    (0.8063, 0.35616, None),
    (-2.9938, 0.12068, 1.6441),
    (INF, 0.16223, None),
    (INF, 0.15518, 1.6441),  # 5
    (-2.1862, 0.00172, None),
    (0.9065, 0.06166, 1.7845),
    (0.6183, 0.3056, None),
    (0.981, 0.4884, 1.744),
    (-0.8015, 0.0863, 1.6622),  # 10
    (-2.283, 0.26028, None),
    (-0.9843, 0.0427, 1.8466),
    (1.6384, 0.06852, None),
    (-2.127, 0.096, 1.7223),
    (-0.78, 0.00355, None),  # 15
    (9.581, 0.12045, 1.772),
    (-1.26038, 1.2586, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-7")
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
