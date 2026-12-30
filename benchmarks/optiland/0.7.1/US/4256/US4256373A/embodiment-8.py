"""Fisheye lens, 9 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.49, 0.1308, 1.713),  # 1
    (0.9129, 0.5754, None),
    (2.9563, 0.0981, 1.62041),
    (0.7641, 0.3269, None),
    (1.437, 0.425, 1.59551),  # 5
    (-0.891, 0.0981, 1.61762),
    (-5.7603, 0.0066, None),
    (2.8357, 0.1569, 1.59551),
    (-3.1139, 0.0129, None),
    (-3.2992, 0.0523, 1.7106),  # 10
    (3.2996, 0.1274, None),
    (INF, 0.0916, 1.5186),
    (INF, 0.1962, None),
    (-6.0974, 0.3641, 1.497),
    (-1.0247, 0.0066, None),  # 15
    (3.1347, 0.2943, 1.48749),
    (-0.8274, 0.0916, 1.80518),
    (-1.7774, 2.368312, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256373A/embodiment-8")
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
