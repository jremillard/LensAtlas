"""Enlarger lens, 7 elements, 58.59 mm, f/6.5. Optiland 0.7.1.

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
DISTANCE = 450.23  # of the object

ROWS = [  # radius, thickness, index
    (80.654, 1.85, 1.73447),  # 1
    (25.776, 6.65, None),
    (-55.91, 3.78, 1.77331),
    (48.812, 1.0, None),
    (52.056, 11.75, 1.5482),  # 5
    (-56.919, 21.72, None),
    (131.23, 10.59, 1.61374),
    (-84.526, 42.02, None),
    (-66.228, 1.4, 1.78566),
    (70.87, 3.5, 1.497),  # 10
    (-46.321, 0.5, None),
    (133.13, 3.0, 1.48749),
    (-60.082, 141.9825, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311363A/embodiment-3")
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
