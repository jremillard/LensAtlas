"""Camera lens, 11 elements, 100 mm, f/3.5. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (178.76, 21.74, 1.804),  # 1
    (328.51, 0.54, None),
    (146.17, 8.15, 1.713),
    (60.03, 40.06, None),
    (109.36, 8.15, 1.713),  # 5
    (56.62, 8.23, None),
    (116.18, 5.43, 1.713),
    (56.14, 6.8, None),
    (160.99, 21.24, 1.59551),
    (-407.21, 0.82, None),  # 10
    (230.55, 5.43, 1.804),
    (62.57, 42.45, 1.61659),
    (-71.94, 8.7, None),
    (-130.41, 37.34, 1.80518),
    (323.41, 3.26, None),  # 15
    (-270.88, 12.5, 1.48606),
    (-73.41, 0.82, None),
    (-292.45, 14.13, 1.48606),
    (-108.62, 0.82, None),
    (-254.89, 15.49, 1.48606),  # 20
    (-110.77, 202.241889, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3976366A/claim-11")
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
