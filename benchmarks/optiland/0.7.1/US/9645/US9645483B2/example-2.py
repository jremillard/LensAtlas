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

POSITIONS = {  # d23, d26, d30, d33
    1: (6.258, 13.347, 3.34, -600.0),
    2: (4.0, 14.899, 4.046, -477.856),
    3: (8.43, 11.886, 2.629, -783.266),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (10.6887, 2.256e-05, -2.9271e-08, 5.817e-11, -1.583e-12, 0.0, 0.0),
    27: (0.0, -2.9394e-05, 2.1417e-08, 7.0692e-12, -5.491e-15, 0.0, 0.0),
    28: (0.0, -3.6119e-05, 3.0832e-08, -1.2808e-11, 5.867e-15, 0.0, 0.0),
    31: (3.286, 8.7171e-06, 1.0738e-08, -2.1432e-11, 1.505e-14, -3.712e-18, 0.0),
    32: (-1.0, -2.0641e-06, 1.2327e-08, -9.4443e-12, -4.8984e-15, 9.211e-18, -3.268e-21),
    33: (-1.0, -3.5591e-08, 7.8594e-12, -1.1557e-14, 2.606e-18, -3.308e-22, 1.623e-26),
}  # fmt: skip


def rows(d23, d26, d30, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (INF, 27.908, 1.51633),  # 1
        (INF, 0.0, None),
        (37.055, 9.8, 1.497),
        (-75.656, 0.2, None),
        (32.631, 7.2, 1.497),  # 5
        (-252.276, 0.2, None),
        (65.201, 8.0, 1.51633),
        (-26.798, 1.2, 1.90366),
        (51.045, 0.2, None),
        (21.714, 6.7, 1.51633),  # 10
        (-41.577, 1.6, 1.8322),
        (48.533, 1.0, None),
        (27.127, 6.4, 1.54814),
        (-27.127, 0.615, None),
        (-55.052, 1.2, 1.7859),  # 15
        (30.978, 4.669, None),
        (INF, 6.1, None),
        (147.569, 4.6, 1.76182),
        (-35.372, 4.3, None),
        (73.931, 1.4, 1.79952),  # 20
        (39.245, 24.204, None),
        (50.825, 9.0, 1.60311),
        (682.347, d23, None),
        (1364.149, 7.0, 1.62299),
        (-81.901, 2.5, 1.80518),  # 25
        (-166.443, d26, None),
        (-65.991, 3.5, 1.53116),
        (376.064, 8.951, None),
        (-44.448, 2.8, 1.80518),
        (-102.234, d30, None),  # 30
        (-78.956, 3.5, 1.53116),
        (221.059, 114.717, None),
        (-63.19, d33, "mirror"),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9645483B2/example-2")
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
