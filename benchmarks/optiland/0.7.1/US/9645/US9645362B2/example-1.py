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

POSITIONS = {  # d21, d23, d25, d29, d34
    1: (23.996, 2.753, 6.845, 12.105, -600.0),
    2: (24.133, 1.5, 6.831, 13.234, -477.35),
    3: (23.834, 3.999, 6.866, 11.0, -783.927),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (41.7552, -2.7588e-05, 4.4936e-07, -2.7734e-09, 1.1565e-11, -2.0673e-14, 0.0),
    13: (4.8011, -1.1587e-05, 4.5419e-07, -3.0749e-09, 1.2463e-11, -2.7707e-14, 0.0),
    28: (0.0, -1.7926e-05, 2.4112e-08, -8.4914e-12, -2.1642e-15, 0.0, 0.0),
    29: (0.0, -2.114e-05, 2.3908e-08, -9.6403e-12, 0.0, 0.0, 0.0),
    32: (3.286, 2.8102e-06, 4.2059e-09, 4.2001e-12, -1.3317e-14, 7.4306e-18, 0.0),
    33: (-1.0, -1.0542e-05, 1.5971e-08, -1.732e-11, 1.4535e-14, -1.0344e-17, 3.7595e-21),
    34: (-1.0, 2.4351e-08, -2.8251e-11, 2.8195e-15, -4.9422e-19, 3.9175e-23, -2.1047e-27),
}  # fmt: skip


def rows(d21, d23, d25, d29, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (INF, 27.908, 1.51633),  # 1
        (INF, 0.0, None),
        (40.014, 7.2, 1.497),
        (-255.649, 0.2, None),
        (36.347, 7.8, 1.497),  # 5
        (-152.931, 0.2, None),
        (29.838, 9.2, 1.48749),
        (-37.003, 1.2, 1.90366),
        (26.317, 0.1, None),
        (16.951, 7.5, 1.48749),  # 10
        (-838.804, 0.1, None),
        (113.564, 1.6, 1.7432),
        (30.0, 0.1, None),
        (18.311, 8.0, 1.53172),
        (-16.68, 1.2, 1.79952),  # 15
        (34.631, 4.0, None),
        (INF, 3.28, None),
        (172.34, 4.2, 1.76182),
        (-28.82, 5.137, None),
        (65.966, 1.4, 1.79952),  # 20
        (38.454, d21, None),
        (65.125, 8.5, 1.58913),
        (-573.281, d23, None),
        (94.051, 9.0, 1.6968),
        (-132.718, d25, None),  # 25
        (-78.738, 2.5, 1.80518),
        (-416.408, 6.327, None),
        (-96.291, 3.5, 1.53116),
        (187.907, d29, None),
        (-81.006, 2.8, 1.80518),  # 30
        (-345.99, 2.5, None),
        (-78.832, 3.5, 1.53116),
        (110.871, 120.0, None),
        (-63.642, d34, "mirror"),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9645362B2/example-1")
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
