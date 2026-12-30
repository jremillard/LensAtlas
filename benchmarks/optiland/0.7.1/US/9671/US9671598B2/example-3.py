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

POSITIONS = {  # d21, d23, d27, d29, d34
    1: (24.532, 3.955, 9.142, 9.847, -600.0),
    2: (24.415, 2.0, 10.254, 10.861, -475.698),
    3: (25.047, 6.769, 7.714, 8.0, -974.783),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (6.4461, 2.2175e-05, -1.6365e-08, 7.521e-11, -1.5183e-12, 0.0, 0.0),
    28: (0.0, -1.268e-05, 1.8029e-08, -1.1193e-11, 4.8015e-15, 0.0, 0.0),
    29: (0.0, -2.2927e-05, 2.2016e-08, -1.5103e-11, 6.2559e-15, 0.0, 0.0),
    32: (3.286, 9.5153e-06, 1.1223e-08, -2.0865e-11, 1.1925e-14, -3.0782e-18, 0.0),
    33: (-1.0, 1.5255e-06, 1.0843e-08, -8.3444e-12, -1.484e-15, 8.2465e-19, 4.8363e-22),
    34: (-1.0, 2.7182e-08, -1.3766e-11, -5.3481e-15, 1.4526e-18, -1.9708e-22, 9.1483e-27),
}  # fmt: skip


def rows(d21, d23, d27, d29, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (INF, 27.908, 1.51633),  # 1
        (INF, 0.0, None),
        (40.191, 8.456, 1.497),
        (-119.236, 0.2, None),
        (40.835, 7.8, 1.497),  # 5
        (-96.666, 0.2, None),
        (44.591, 9.6, 1.51633),
        (-26.059, 1.2, 1.90366),
        (42.427, 0.2, None),
        (19.505, 6.8, 1.51633),  # 10
        (-120.03, 1.6, 1.854),
        (39.895, 1.0, None),
        (26.667, 6.4, 1.54814),
        (-27.294, 0.986, None),
        (-51.302, 1.2, 1.7859),  # 15
        (31.966, 4.0, None),
        (INF, 5.905, None),
        (139.58, 4.6, 1.76182),
        (-34.639, 3.798, None),
        (66.572, 1.4, 1.79952),  # 20
        (35.7, d21, None),
        (54.749, 8.765, 1.58913),
        (-1483.212, d23, None),
        (460.597, 8.0, 1.6516),
        (-75.696, 5.453, None),  # 25
        (-53.212, 2.5, 1.80518),
        (-119.728, d27, None),
        (-58.176, 3.5, 1.53116),
        (128.586, d29, None),
        (-125.246, 2.8, 1.80518),  # 30
        (1912.349, 2.0, None),
        (-78.179, 3.5, 1.53116),
        (-3823.231, 113.625, None),
        (-61.466, d34, "mirror"),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9671598B2/example-3")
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
print(json.dumps(out))
