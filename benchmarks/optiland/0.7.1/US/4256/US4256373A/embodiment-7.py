"""Fisheye lens, 8 elements, 1 mm, f/2.8. Optiland 0.7.1.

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
    (4.1794, 0.1308, 1.713),  # 1
    (0.6823, 0.5753, None),
    (3.428, 0.0981, 1.62041),
    (0.784, 0.2162, None),
    (0.9605, 0.346, 1.66892),  # 5
    (-2.6786, 0.0432, None),
    (-1.5868, 0.0618, 1.6935),
    (0.7823, 0.2471, 1.66755),
    (-3.4689, 0.0309, None),
    (INF, 0.0927, 1.5186),  # 10
    (INF, 0.1853, None),
    (-52.857, 0.2101, 1.497),
    (-1.138, 0.0062, None),
    (6.6122, 0.3089, 1.48749),
    (-0.635, 0.0618, 1.80518),  # 15
    (-1.2749, 2.240512, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256373A/embodiment-7")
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
