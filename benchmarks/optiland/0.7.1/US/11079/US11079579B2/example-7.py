"""Projection system with three curved mirrors, 8 lenses, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.43  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, 3.044e-06, -4.303e-10, 1.18e-11, 0.0, 0.0),
    14: (-0.344, 6.327e-07, -6.008e-09, -4.187e-12, 0.0, 0.0),
    17: (-0.9733, 3.037e-07, -3.296e-09, 0.0, 0.0, 0.0),
    18: (0.0, 1.068e-06, -9.028e-10, 0.0, 0.0, 0.0),
    19: (-0.8852, 3.962e-07, 0.0, 0.0, 1.34e-17, -4.737e-21),
    21: (-1.813, -1.084e-08, 1.19e-12, 1.026e-16, 9.909e-21, -4.067e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 40.0, 1.516),  # 1
    (INF, 3.96, None),
    (62.8, 4.0, 1.713),
    (-170.5, -0.01, None),
    (51.65, 4.14, 1.606),  # 5
    (120.31, 15.07, None),
    (36.76, 6.0, 1.595),
    (-34.5, 1.38, 1.883),
    (43.67, 5.83, None),
    (INF, 2.82, None),  # 10
    (-451.42, 5.0, 1.497),
    (-44.49, 14.67, None),
    (104.08, 10.46, 1.595),
    (-33.99, 2.31, None),
    (-25.21, 2.0, 1.883),  # 15
    (-74.55, 14.21, None),
    (-50.86, 5.57, 1.883),
    (-34.24, 218.7, None),
    (-83.28, -125.8, "mirror"),
    (221.56, 109.97, "mirror"),  # 20
    (189.72, -807.6, "mirror"),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11079579B2/example-7")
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
