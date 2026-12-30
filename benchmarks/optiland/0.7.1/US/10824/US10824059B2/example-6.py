"""Projection system with a curved mirror, 6 lenses, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.14  # no value depends on it

POSITIONS = {  # d10, d12, d14, d15
    1: (26.68, 5.155, 140.724, -376.756),
    2: (26.134, 5.202, 141.225, -305.86),
    3: (27.486, 5.118, 139.956, -503.928),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (0.0, 0.0, -6.8964e-06, 0.0, 1.1594e-08, 0.0, -4.5818e-12, 0.0, 3.2041e-13, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.0, 4.137e-05, 0.0, 1.3996e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, -0.00018207, 0.0, -1.7112e-07, 0.0, 3.5106e-09, 0.0, -2.4709e-12, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -0.00017074, 0.0, 7.9482e-07, 0.0, -3.4158e-09, 0.0, 1.2368e-11, 0.0, 0.0, 0.0, 0.0),
    13: (-1.0, 1.387e-05, 2.9341e-05, 4.3396e-07, 3.4114e-07, 1.2704e-09, -5.0653e-09, 0.0, 1.8614e-11, 0.0, -2.5474e-14, 0.0, 0.0),
    14: (0.0, 0.0, -1.7758e-05, 0.0, -4.8134e-07, 0.0, 1.0297e-09, 0.0, 1.7032e-13, 0.0, -3.9102e-15, 0.0, 0.0),
    15: (-2.36678, -1.6949e-05, 1.9216e-07, -5.983e-08, 1.2839e-09, -1.0566e-11, 1.0607e-13, 0.0, -7.2515e-18, 0.0, -2.6254e-20, 0.0, 8.1641e-24),
}  # fmt: skip


def rows(d10, d12, d14, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (INF, 22.92, 1.51633),  # 1
        (INF, 1.0, None),
        (19.65, 9.0, 1.61881),
        (-21.338, 1.729, None),
        (-24.111, 1.0, 2.00069),  # 5
        (-61.886, 20.002, None),
        (INF, 3.0, None),
        (-27.009, 4.0, 1.59551),
        (-10.097, 1.0, 2.001),
        (-14.448, d10, None),  # 10
        (42.699, 4.0, 1.53116),
        (-49.865, d12, None),
        (1178.074, 2.0, 1.53116),
        (19.155, d14, None),
        (-33.31, d15, "mirror"),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10824059B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
