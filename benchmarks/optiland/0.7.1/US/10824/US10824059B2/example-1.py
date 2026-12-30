"""Projection system with a curved mirror, 11 lenses, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.14  # no value depends on it

POSITIONS = {  # d17, d19, d21, d22
    1: (5.808, 7.587, 60.119, -376.756),
    2: (5.652, 7.614, 60.247, -305.59),
    3: (5.946, 7.552, 60.016, -503.072),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, 2.6279e-05, 7.5019e-08, 1.8515e-10, 0.0, 0.0, 0.0),
    9: (0.0, 4.8641e-05, -1.6686e-08, -1.7012e-09, 0.0, 0.0, 0.0),
    18: (0.0, -0.00022504, 1.7238e-06, -1.5666e-08, 0.0, 0.0, 0.0),
    19: (0.0, -0.00023357, 2.9542e-06, -1.5173e-08, 0.0, 0.0, 0.0),
    20: (-0.52745, 0.00015923, 1.5304e-06, -4.5527e-09, 0.0, 0.0, 0.0),
    21: (0.0, 4.8134e-05, -4.5729e-07, 1.9175e-09, -5.453e-12, 0.0, 0.0),
    22: (-0.60293, 3.0133e-06, -1.7929e-09, 1.6901e-12, -7.3894e-16, 3.3042e-20, 6.1366e-23),
}  # fmt: skip


def rows(d17, d19, d21, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 22.92, 1.51633),  # 1
        (INF, 1.0, None),
        (41.478, 5.195, 1.92286),
        (-44.377, 0.15, None),
        (38.163, 6.0, 1.497),  # 5
        (-18.859, 1.0, 1.92286),
        (25.459, 0.15, None),
        (12.5, 6.166, 1.497),
        (-100.333, 2.294, None),
        (11.483, 5.5, 1.48749),  # 10
        (-11.328, 1.0, 2.001),
        (8.663, 4.5, 1.92286),
        (-24.491, 1.051, None),
        (INF, 4.0, None),
        (-24.932, 1.0, 2.001),  # 15
        (13.443, 3.0, 1.84666),
        (-30.427, d17, None),
        (14.32, 3.5, 1.53116),
        (34.843, d19, None),
        (-9.588, 2.0, 1.53116),  # 20
        (-101.953, d21, None),
        (-29.99, d22, "mirror"),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10824059B2/example-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
