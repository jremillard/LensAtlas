"""Miniature camera lens, 2 elements, 2.856 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it
DISTANCE = 1000.0  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-2.75211, -0.0312854, 0.70636, 0.0, -2.26249, 0.0, 11.225, 0.0, -25.4535, 0.0, 19.5012, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-20.8537, -0.00940036, 0.783522, 0.0, -1.67942, 0.0, 9.44396, 0.0, -22.61, 0.0, 5.03032, 0.0, 202.874, 0.0, -406.727, 0.0, 0.0, 0.0, 0.0),
    5: (-50.0, -0.0201914, -0.136749, 0.0, -1.28693, 0.0, 2.01103, 0.0, 8.36091, 0.0, -39.7735, 0.0, 32.4045, 0.0, 31.9637, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, 0.028071, 0.0, -0.203254, 0.0, 0.155952, 0.0, -0.0473225, 0.0, -0.00890531, 0.0, 0.00181231, 0.0, 0.00636243, 0.0, -0.00317275, 0.0, 0.000392206),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (INF, -0.1232, None),
    (0.9181, 0.7015, 1.58313),
    (1.6817, 0.5159, None),
    (-8.4659, 1.2482, 1.58313),  # 5
    (INF, 0.1645, None),
    (INF, 0.21, 1.51633),
    (INF, 0.354, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7948689B2/example-12")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f_e1"] = focal_length(build(ROWS[2:4], first=3))
out["f_e2"] = focal_length(build(ROWS[4:6], first=5))
print(json.dumps(out))
