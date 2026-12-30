"""Enlarger lens, 7 elements, 58.82 mm, f/6.5. Optiland 0.7.1.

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
DISTANCE = 451.18  # of the object

ROWS = [  # radius, thickness, index
    (71.82, 2.35, 1.73692),  # 1
    (26.32, 6.5, None),
    (-32.581, 2.0, 1.7762),
    (63.302, 14.0, 1.55156),
    (-35.147, 20.35, None),  # 5
    (58.561, 15.0, 1.51978),
    (-147.97, 40.5, None),
    (-60.595, 1.5, 1.78927),
    (48.318, 6.0, 1.49845),
    (-48.318, 1.0, None),  # 10
    (75.199, 5.0, 1.48915),
    (-65.348, 134.2415, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311363A/embodiment-1")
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
out["back_infinity"] = focus(lens)
print(json.dumps(out))
