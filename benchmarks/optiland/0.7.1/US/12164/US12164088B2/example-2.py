"""Projection lens with an image inside, 23 elements, 4.62 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 35
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (0.0, 0.00151378427, -0.000361871436, 3.715163e-05, 1.41382704e-06, -4.03837108e-07, 1.34412126e-08, 1.11154356e-09, -8.1850055e-11, -4.75118567e-13, 1.81585701e-13, -3.14725898e-15, -1.8433955e-16, 6.4358772e-18, 6.18536633e-20, -4.98967358e-21, 2.64209286e-23, 1.4249557e-24, -1.79884261e-26),
    4: (-1.382489973, 0.00170244598, -0.000443533947, 4.2886253e-05, 1.21555372e-06, -2.33368229e-07, -5.51855328e-09, 9.56497853e-10, 6.33822558e-12, -2.0058595e-12, -3.29684336e-15, 2.46802302e-15, 5.61820615e-18, -1.80959461e-18, -1.14719399e-20, 7.26398179e-22, 9.60785829e-24, -1.24097518e-25, -2.75717433e-27),
    23: (-1.609647592, 0.0, 0.000119723221, -1.99294195e-05, 1.59015148e-06, 1.12868492e-07, -1.66550291e-08, -6.59960378e-10, 8.9534527e-11, 3.65764664e-12, -2.83075045e-13, -2.09154199e-14, 8.82866412e-16, 6.8137631e-17, -2.50312018e-18, -1.04036978e-19, 3.95321631e-21, 5.93757552e-23, -2.39677872e-24),
    24: (-2.0987519, 0.0, 0.000113999407, -1.20436023e-05, -7.41112754e-08, 2.46750913e-07, -1.08920546e-08, -2.04405344e-09, 1.24695182e-10, 8.18678311e-12, -6.0766441e-13, -1.87735801e-14, 1.65482394e-15, 2.5537309e-17, -2.65966284e-18, -1.9010043e-20, 2.36747747e-21, 5.78115416e-24, -8.98666077e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (48.6558, 2.0009, 1.804),  # 1
    (26.7859, 3.8927, None),
    (INF, 2.0006, 1.58313),
    (25.0, 2.9534, None),
    (24.8954, 1.2, 1.84666),  # 5
    (17.5232, 4.9883, None),
    (33.8183, 1.1, 1.7725),
    (12.4414, 13.7947, None),
    (-18.4767, 1.801, 1.48749),
    (-46.344, 2.1271, None),  # 10
    (-16.9385, 5.137, 1.51742),
    (-20.7967, 2.2473, None),
    (92.1846, 7.955, 1.8061),
    (-70.3842, 2.6404, None),
    (98.6798, 3.0261, 1.744),  # 15
    (-107.055, 35.2385, None),
    (34.877, 12.9637, 1.497),
    (-24.7742, 1.3015, 1.84666),
    (100.9716, 0.1009, None),
    (47.2892, 1.2923, 1.84666),  # 20
    (28.35, 17.0099, 1.497),
    (-33.9899, 7.3827, None),
    (-33.8218, 3.1385, 1.58313),
    (-28.4897, 13.2416, None),
    (68.5842, 9.6362, 1.80518),  # 25
    (-170.2587, 102.6629, None),
    (48.2591, 1.5009, 1.84666),
    (25.3007, 7.0382, 1.801),
    (-19502.0153, 18.835, None),
    (144.3395, 0.9231, 1.84666),  # 30
    (24.6861, 7.9878, 1.5168),
    (-99.0039, 1.4813, None),
    (63.2507, 2.5191, 1.80518),
    (-395.906, 0.0007, None),
    (INF, 14.5302, None),  # 35
    (-21.2319, 0.9231, 1.7725),
    (23.3661, 5.6939, 1.497),
    (-34.8472, 4.5056, None),
    (122.9483, 7.9055, 1.497),
    (-23.1962, 2.001, None),  # 40
    (128.7322, 3.3417, 1.84666),
    (-155.9381, 12.7168, None),
    (INF, 26.05, 1.51633),
    (INF, 0.0, None),  # 44
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12164088B2/example-2")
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


out = {}
lens = build(ROWS)
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
