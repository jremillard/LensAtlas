"""Projection system with a curved mirror, 17 lenses, f/1.6. Optiland 0.7.1.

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

POSITIONS = {  # d22, d27, d36, d37
    1: (69.44, 6.67, 119.25, -411.8),
    2: (73.28, 1.84, 120.24, -336.5),
    3: (64.99, 12.33, 118.04, -599.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    13: (-1.53395, -7.13761e-06, -1.04166e-06, 6.21981e-08, -2.19451e-09, 4.79661e-11, -6.57823e-13, 5.49431e-15, -2.5487e-17, 5.01106e-20),
    14: (0.0, 1.52146e-05, -2.75373e-07, 2.21133e-08, -9.77636e-10, 2.5182e-11, -3.92612e-13, 3.64202e-15, -1.84728e-17, 3.92928e-20),
    26: (0.0, 8.23069e-07, -5.60267e-08, 1.0855e-10, -9.56701e-14, -2.28974e-18, 9.25671e-20, -9.45577e-23, 4.32918e-26, -8.12555e-30),
    27: (0.0, 3.36971e-06, -8.80457e-08, 2.27532e-10, -3.63635e-13, 3.88477e-16, -2.79438e-19, 1.29558e-22, -3.48184e-26, 4.05114e-30),
    31: (0.0, -1.41222e-05, 8.65434e-08, -1.99659e-10, 2.5159e-13, -1.9114e-16, 8.76057e-20, -2.27636e-23, 2.7563e-27, -6.57686e-32),
    32: (0.0, -2.11105e-05, 1.5038e-07, -3.94211e-10, 5.71333e-13, -5.14453e-16, 2.94577e-19, -1.04757e-22, 2.11806e-26, -1.8687e-30),
    33: (0.0, 2.39693e-05, -1.13389e-08, -7.96189e-11, 2.03185e-13, -2.50062e-16, 1.81449e-19, -7.84292e-23, 1.86971e-26, -1.89533e-30),
    34: (0.0, 1.80129e-05, -3.42863e-08, -1.80203e-11, 1.18768e-13, -1.75777e-16, 1.3702e-19, -6.05467e-23, 1.42797e-26, -1.39365e-30),
    37: (-1.06883, 1.84457e-07, -8.75173e-11, 9.85365e-15, 7.45769e-18, -5.44226e-21, 1.66918e-24, -2.79313e-28, 2.47696e-32, -9.13006e-37),
}  # fmt: skip


def rows(d22, d27, d36, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (INF, 29.86, 1.5163),  # 1
        (INF, 0.0, None),
        (50.77, 6.111, 1.84666),
        (-102.01, 0.634, None),
        (35.37, 6.373, 1.48749),  # 5
        (-523.46, 0.2, None),
        (28.11, 7.375, 1.48749),
        (-26.92, 1.5, 1.84666),
        (16.25, 0.2, None),
        (15.87, 7.72, 1.48749),  # 10
        (-18.55, 1.5, 1.84666),
        (101.47, 0.2, None),
        (27.3, 5.258, 1.68948),
        (-21.15, 0.2, None),
        (-51.16, 1.5, 1.90366),  # 15
        (16.69, 5.09, 1.84666),
        (-28.77, -1.055, None),
        (INF, 1.555, None),
        (-38.97, 1.038, 1.83481),
        (30.71, 14.474, None),  # 20
        (-128.59, 3.085, 1.84666),
        (-39.61, d22, None),
        (INF, -35.0, None),
        (INF, 0.0, None),
        (INF, 35.0, None),  # 25
        (48.76, 6.0, 1.53113),
        (41.05, d27, None),
        (94.56, 3.0, 1.84666),
        (63.02, 10.0, 1.68893),
        (141.6, 0.5, None),  # 30
        (58.36, 6.4, 1.53113),
        (62.23, 14.821, None),
        (149.84, 6.0, 1.53113),
        (49.88, 14.913, None),
        (-164.35, 3.0, 1.90366),  # 35
        (173.92, d36, None),
        (-57.88, d37, "mirror"),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12235465B2/example-3")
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
