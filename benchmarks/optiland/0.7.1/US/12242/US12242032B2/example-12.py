"""Miniature camera lens, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.7633, 0.01527, 0.01019, 0.0604, -0.2258, 0.35306, -0.2845, 0.11676, -0.0196, 0.0),
    2: (36.2518, -0.0857, 0.28623, -0.6478, 0.9663, -0.9184, 0.52698, -0.1654, 0.02147, 0.0),
    3: (-2.2692, -0.1619, 0.40214, -0.7024, 0.86766, -0.7104, 0.37031, -0.1094, 0.01364, 0.0),
    4: (-0.5501, -0.0782, 0.07842, 0.32154, -1.2153, 1.98953, -1.7497, 0.81604, -0.1565, 0.0),
    5: (0.0, -0.0637, 0.03982, -0.1864, 0.37638, -0.5082, 0.40475, -0.1698, 0.02998, 0.0),
    6: (0.0, -0.099, 0.02, 0.02036, -0.1635, 0.24341, -0.2157, 0.1109, -0.0238, 0.0),
    7: (25.107, -0.1211, -0.2111, 0.49819, -0.7382, 0.7709, -0.5844, 0.26919, -0.0523, 0.0),
    8: (-99.0, 0.00624, -0.3995, 0.51975, -0.4722, 0.40416, -0.2607, 0.09371, -0.0133, 0.0),
    9: (-69.265, 0.08083, -0.1563, -0.2824, 0.61355, -0.4491, 0.15873, -0.0272, 0.00181, 0.0),
    10: (3.04238, 0.24647, -0.5089, 0.39539, -0.1641, 0.04036, -0.006, 0.00051, -2e-05, 0.0),
    11: (-99.0, 0.12569, -0.2316, 0.18601, -0.0999, 0.03252, -0.0059, 0.00056, -2e-05, 0.0),
    12: (-3.663, 0.14498, -0.1575, 0.09504, -0.0383, 0.01029, -0.0017, 0.00015, -6e-06, 0.0),
    13: (-2.6499, -0.0877, -0.0968, 0.12134, -0.0535, 0.01276, -0.0017, 0.00013, -4e-06, 0.0),
    14: (-1.0624, -0.3185, 0.22606, -0.1296, 0.05544, -0.0167, 0.00337, -0.0004, 3.1e-05, -1e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.725845, 0.726326, 1.546),  # 1
    (12.83315, 0.055329, None),
    (5.358298, 0.181707, 1.667),
    (2.541322, 0.401791, None),
    (8.435541, 0.408349, 1.546),  # 5
    (7.874557, 0.186858, None),
    (6.705131, 0.298547, 1.546),
    (27.19617, 0.256118, None),
    (-3.28751, 0.241636, 1.667),
    (-4.34069, 0.090002, None),  # 10
    (5.401728, 0.493563, 1.546),
    (-1.72062, 0.282074, None),
    (-3.99594, 0.300688, 1.546),
    (1.586532, 0.212709, None),
    (INF, 0.11, 1.518),  # 15
    (INF, 0.78, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12242032B2/example-12")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
