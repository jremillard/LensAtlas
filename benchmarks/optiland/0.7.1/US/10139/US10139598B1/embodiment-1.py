"""Miniature camera lens, 7 elements, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.33053, -0.0016336, 0.038867, -0.094718, 0.17233, -0.17672, 0.096654, -0.022257),
    2: (12.752, -0.14419, 0.13176, -0.011783, -0.18737, 0.22506, -0.11572, 0.020822),
    3: (13.834, -0.24882, 0.24819, -0.031171, -0.2981, 0.31035, -0.10344, -0.0015138),
    4: (6.8667, -0.16789, 0.14576, -0.032439, -0.054853, -0.35759, 0.64996, -0.32581),
    5: (52.359, -0.064736, -0.03131, 0.30341, -1.3927, 2.5091, -2.2134, 0.77654),
    6: (0.0, -0.021914, -0.026972, -0.0048457, -0.00069702, -0.0032415, 0.0016851, 0.0059607),
    7: (0.0, -0.024017, -0.0010469, 0.0047381, 0.0066446, 0.0014116, -0.00041867, -3.5434e-05),
    8: (87.085, -0.097858, 0.11621, -0.15202, 0.0056626, 0.16525, -0.16007, 0.049962),
    9: (11.129, -0.29879, 0.30915, -0.36815, 0.31647, -0.25725, 0.14643, -0.03943),
    10: (-122.32, -0.24153, 0.020449, 0.20271, -0.33245, 0.26613, -0.1025, 0.015035),
    11: (175.97, -0.011213, -0.11792, 0.13974, -0.12332, 0.06424, -0.017162, 0.0018307),
    12: (-38.628, 0.063024, -0.0055306, -0.047547, 0.029577, -0.008018, 0.0010646, -5.4828e-05),
    13: (2.0163, -0.24109, 0.19573, -0.089282, 0.025467, -0.0043219, 0.00039604, -1.4977e-05),
    14: (-14.154, -0.15048, 0.097936, -0.046095, 0.012947, -0.0021033, 0.000182, -6.4179e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.643, 0.617, 1.5435),  # 1
    (4.427, 0.07, None),
    (4.238, 0.196, 1.6614),
    (2.81, 0.239, None),
    (7.588, 0.296, 1.5435),  # 5
    (-13.437, 0.077, None),
    (-10.783, 0.302, 1.5435),
    (-35.517, 0.281, None),
    (4.476, 0.297, 1.6355),
    (3.89, 0.238, None),  # 10
    (-71.948, 0.17, 1.847),
    (-3.332, 0.628, None),
    (-5.572, 0.247, 1.5348),
    (1.884, 0.3, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.395, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10139598B1/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
