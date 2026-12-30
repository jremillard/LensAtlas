"""Zoom projection lens with a long back focus, F/2.1. Optiland 0.7.1.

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
DISTANCE = 2000.0  # of the object

POSITIONS = {  # d6, d10, d16
    1: (7.0, 11.43, 11.3),
    2: (39.34, 4.95, 17.66),
}

ASPHERES = {  # surface: K, A4, A6
    26: (-1.6967, 2.60377e-07, -1.28585e-09),
}  # fmt: skip


def rows(d6, d10, d16):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (94.64, 8.67, 1.729),  # 1
        (542.47, 0.0, None),
        (75.38, 5.84, 1.804),
        (34.38, 8.67, None),
        (525.1, 2.1, 1.729),  # 5
        (35.98, d6, None),
        (-8984.87, 6.37, 1.816),
        (-74.15, 5.71, None),
        (-200.69, 2.1, 1.606),
        (33.65, d10, None),  # 10
        (164.41, 2.1, 1.532),
        (54.68, 1.81, None),
        (102.23, 8.55, 1.75),
        (-60.44, 0.65, None),
        (-51.73, 10.0, 1.439),  # 15
        (-137.82, d16, None),
        (-145.07, 10.0, 1.487),
        (-37.62, 63.14, None),
        (60.01, 8.68, 1.487),
        (-59.93, 0.0, None),  # 20
        (-59.93, 2.1, 1.835),
        (36.0, 0.0, None),
        (36.0, 10.45, 1.487),
        (-80.02, 0.0, None),
        (59.82, 10.04, 1.487),  # 25
        (-57.29, 51.47138, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6449101B1/lens-x")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["image_shift"] = focus(lens)
print(json.dumps(out))
