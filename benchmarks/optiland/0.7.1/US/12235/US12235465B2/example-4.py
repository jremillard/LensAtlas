"""Projection system with a curved mirror, 17 lenses, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.12  # no value depends on it

POSITIONS = {  # d18, d20, d22, d23, d27, d36, d37
    1: (2.05, 6.75, 12.27, 60.36, 7.15, 118.05, -411.8),
    2: (2.05, 6.75, 12.27, 64.72, 1.82, 119.02, -336.3),
    3: (2.05, 6.75, 12.27, 56.88, 11.69, 116.99, -600.83),
    4: (1.22, 7.95, 11.87, 60.36, 7.15, 118.05, -432.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    13: (-0.737987, -1.9884e-06, -1.02912e-06, 6.21047e-08, -2.19438e-09, 4.79744e-11, -6.57778e-13, 5.49336e-15, -2.5502e-17, 5.03261e-20),
    14: (0.0, 1.15262e-05, -2.56569e-07, 2.21465e-08, -9.77367e-10, 2.51783e-11, -3.92691e-13, 3.64219e-15, -1.84581e-17, 3.9265e-20),
    26: (0.0, 1.95171e-06, -5.79023e-08, 1.06364e-10, -7.29356e-14, -6.87698e-17, 1.93714e-19, -1.79792e-22, 8.07943e-26, -1.48422e-29),
    27: (0.0, 5.15364e-06, -9.2818e-08, 2.38025e-10, -3.81293e-13, 4.07372e-16, -2.91041e-19, 1.32899e-22, -3.49083e-26, 3.93972e-30),
    31: (0.0, -1.40186e-05, 8.58875e-08, -1.9804e-10, 2.48241e-13, -1.86525e-16, 8.28766e-20, -1.93653e-23, 1.36211e-27, 1.67493e-31),
    32: (0.0, -2.19476e-05, 1.57644e-07, -4.20311e-10, 6.24877e-13, -5.83007e-16, 3.49929e-19, -1.31931e-22, 2.8532e-26, -2.70496e-30),
    33: (0.0, 2.35653e-05, -5.41669e-09, -1.02321e-10, 2.47441e-13, -3.00289e-16, 2.16025e-19, -9.24675e-23, 2.16822e-26, -2.12926e-30),
    34: (0.0, 1.77002e-05, -2.71395e-08, -5.07979e-11, 1.91065e-13, -2.68962e-16, 2.11174e-19, -9.63216e-23, 2.38104e-26, -2.45742e-30),
    37: (-1.06873, 1.48865e-07, -6.64118e-12, -6.63623e-14, 5.02653e-17, -2.10108e-20, 5.35476e-24, -8.27472e-28, 7.12133e-32, -2.6199e-36),
}  # fmt: skip


def rows(d18, d20, d22, d23, d27, d36, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (INF, 29.86, 1.5163),  # 1
        (INF, 0.0, None),
        (66.0, 5.791, 1.84666),
        (-71.87, 0.2, None),
        (33.87, 5.59, 1.48749),  # 5
        (-186.34, 0.2, None),
        (33.62, 7.278, 1.48749),
        (-26.3, 1.5, 1.84666),
        (16.53, 0.2, None),
        (15.92, 7.698, 1.48749),  # 10
        (-19.47, 1.5, 1.84666),
        (80.03, 0.2, None),
        (27.86, 5.428, 1.68948),
        (-21.34, 0.2, None),
        (-40.73, 1.5, 1.90366),  # 15
        (14.28, 5.477, 1.84666),
        (-42.06, -0.723, None),
        (INF, d18, None),
        (-53.61, 1.0, 1.83481),
        (41.26, d20, None),  # 20
        (-74.01, 3.142, 1.84666),
        (-28.45, d22, None),
        (INF, d23, None),
        (INF, -35.0, None),
        (INF, 35.0, None),  # 25
        (47.55, 6.0, 1.53113),
        (40.35, d27, None),
        (85.17, 3.095, 1.84666),
        (63.92, 10.0, 1.68893),
        (126.04, 0.5, None),  # 30
        (49.67, 6.4, 1.53113),
        (53.15, 16.1, None),
        (153.08, 6.0, 1.53113),
        (50.64, 14.14, None),
        (-186.7, 3.0, 1.90366),  # 35
        (145.19, d36, None),
        (-56.79, d37, "mirror"),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12235465B2/example-4")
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
