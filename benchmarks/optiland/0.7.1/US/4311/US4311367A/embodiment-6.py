"""Camera lens, 10 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (187.0, 19.58, 1.50032),  # 1
    (490.62, 0.35, None),
    (130.86, 3.5, 1.50032),
    (59.09, 20.63, None),
    (143.36, 3.85, 1.60729),  # 5
    (50.35, 20.98, None),
    (1398.6, 13.99, 1.77279),
    (67.13, 34.97, 1.62004),
    (-274.91, 0.35, None),
    (103.15, 37.76, 1.58913),  # 10
    (-101.05, 11.89, None),
    (-70.28, 14.69, 1.75692),
    (178.32, 1.71, None),
    (-335.66, 8.39, 1.62299),
    (-69.23, 6.99, None),  # 15
    (-839.16, 10.49, 1.6228),
    (-69.93, 0.35, None),
    (-73.43, 3.5, 1.62588),
    (-86.73, 167.24, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4311367A/embodiment-6")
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
