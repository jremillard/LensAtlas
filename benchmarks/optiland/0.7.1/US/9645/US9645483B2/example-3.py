"""Projection system with a curved mirror, 16 lenses, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.21  # no value depends on it
DISTANCE = 9.4  # of the object

POSITIONS = {  # d23, d29, d34
    1: (8.696, 8.926, -600.0),
    2: (7.698, 9.924, -476.302),
    3: (9.622, 8.0, -785.769),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (8.41675, 2.4683e-05, -3.858e-08, 6.2209e-11, -1.6444e-12, 0.0, 0.0),
    28: (0.0, -4.0508e-05, 2.9622e-08, 7.6834e-13, -3.7931e-15, 0.0, 0.0),
    29: (0.0, -4.7806e-05, 4.2065e-08, -2.1762e-11, 6.5405e-15, 0.0, 0.0),
    32: (3.28595, 8.8431e-06, 1.249e-08, -2.5368e-11, 1.7557e-14, -4.0703e-18, 0.0),
    33: (-1.0, -5.2935e-06, 1.5827e-08, -1.0208e-11, -1.0683e-14, 1.592e-17, -5.8862e-21),
    34: (-1.0, 6.7248e-09, -7.8333e-12, -9.0366e-15, 2.5943e-18, -3.8814e-22, 2.1585e-26),
}  # fmt: skip


def rows(d23, d29, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (INF, 27.908, 1.51633),  # 1
        (INF, 0.0, None),
        (35.306, 7.6, 1.497),
        (-2689.959, 0.2, None),
        (41.762, 7.8, 1.497),  # 5
        (-91.462, 0.2, None),
        (49.537, 9.8, 1.51633),
        (-27.051, 1.2, 1.90366),
        (86.751, 0.2, None),
        (20.529, 8.0, 1.51633),  # 10
        (-30.111, 1.6, 1.854),
        (44.293, 1.0, None),
        (27.026, 6.4, 1.58144),
        (-27.026, 0.811, None),
        (-70.978, 1.2, 1.79952),  # 15
        (28.028, 5.386, None),
        (INF, 5.298, None),
        (123.093, 4.5, 1.76182),
        (-37.022, 3.8, None),
        (253.994, 1.4, 1.79952),  # 20
        (49.571, 21.434, None),
        (63.145, 8.4, 1.58913),
        (-3480.687, d23, None),
        (51.784, 8.2, 1.6968),
        (186.419, 3.141, None),  # 25
        (-659.015, 2.5, 1.80518),
        (114.517, 8.926, None),
        (64.883, 3.5, 1.53116),
        (35.333, d29, None),
        (-126.413, 2.8, 1.80518),  # 30
        (-1094.597, 1.5, None),
        (-71.028, 3.5, 1.53116),
        (159.558, 114.774, None),
        (-61.447, d34, "mirror"),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9645483B2/example-3")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
