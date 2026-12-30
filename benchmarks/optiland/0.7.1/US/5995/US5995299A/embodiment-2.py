"""Zoom lens, 6 elements, 36.22 to 68.03 mm, f/4.5 to 8.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (7.1873, 8.4699),
    2: (1.44, 31.404),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (100.0, -0.0002498859204, 2.165785814186e-06, -4.357368236e-08, 2.446407999e-09),
    12: (0.99213252, 0.0001109560274, -2.590069698e-06, 1.589761287e-08, 4.394952094e-10),
    13: (-0.53318183, 0.0001153374011, 7.566266274e-07, -6.237312952e-08, 4.535111578e-10),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (6.504, 1.81, 1.497),  # 1
        (15.589, 1.43, None),
        (-88.504, 0.84, 1.8475),
        (6.284, 0.01, None),
        (6.284, 2.0, 1.48749),  # 5
        (-16.204, 0.89, None),
        (-12.539, 1.81, 1.75211),
        (-8.902, 1.2, None),
        (INF, 0.9, None),
        (INF, d10, None),  # 10
        (-26.267, 2.72, 1.57309),
        (-12.758, 3.62, None),
        (-7.731, 0.95, 1.755),
        (-62.194, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5995299A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:8], first=1))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
