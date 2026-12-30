"""Camera lens, 8 elements, 3.9 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1126, -0.01151, 0.008921, -0.04187, 0.05921, -0.05451, 0.024989, -0.00358, -0.00138, 0.000474),
    2: (14.0724, -0.03878, -0.01642, 0.10522, -0.26815, 0.41372, -0.39853, 0.23337, -0.07615, 0.010678),
    3: (-96.1793, -0.04648, 0.040731, 0.078391, -0.4348, 1.0867, -1.571, 1.3224, -0.60461, 0.1169),
    4: (-99.0, 0.018721, -0.15095, 0.34597, -1.3444, 3.9593, -6.6086, 6.1906, -3.0726, 0.63308),
    5: (-54.4846, 0.04101, -0.19367, 0.28545, -1.3483, 4.755, -8.5753, 8.4075, -4.3121, 0.90644),
    6: (0.2338, -0.00645, -0.05835, 0.29341, -1.2622, 3.0574, -3.9284, 2.5433, -0.57403, -0.06212),
    7: (76.0496, -0.10465, 0.24375, -1.4681, 5.2362, -12.412, 18.978, -18.018, 9.7196, -2.2656),
    8: (64.2839, -0.21128, 0.20365, -0.57228, 1.2978, -2.3859, 3.2367, -2.9297, 1.5608, -0.36607),
    9: (25.4207, -0.27187, 0.3171, -1.1256, 2.3694, -2.9814, 2.0163, -0.4337, -0.23536, 0.1087),
    10: (6.125, -0.1717, 0.25596, -0.54869, 0.34752, 0.63088, -1.5731, 1.4413, -0.6362, 0.11292),
    11: (-8.1695, -0.20297, 0.37872, -0.46971, 0.089148, 0.44808, -0.59038, 0.32084, -0.0789, 0.006955),
    12: (-96.1153, -0.22004, 0.18922, -0.06588, -0.23978, 0.4506, -0.3662, 0.1557, -0.03271, 0.002569),
    13: (32.3995, 0.004742, -0.13478, 0.13399, -0.09572, 0.026291, 0.020525, -0.02514, 0.010115, -0.00143),
    14: (-22.9247, -0.06353, 0.24191, -0.5555, 0.71382, -0.5442, 0.25038, -0.06828, 0.010187, -0.00064),
    15: (-1.1453, -0.196, 0.054397, 0.01269, 0.009175, -0.01359, 0.005453, -0.00107, 0.000107, -4.4e-06),
    16: (-11.0079, -0.14263, 0.091659, -0.0444, 0.016134, -0.00444, 0.000879, -0.00012, 9.17e-06, -3.3e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.815, 0.665, 1.55),  # 1
    (10.61, 0.1747, None),
    (-75.7663, 0.235, 1.67),
    (-402.586, 0.035, None),
    (12.9754, 0.23, 1.67),  # 5
    (4.1623, 0.1946, None),
    (10.0556, 0.395, 1.55),
    (-9.8622, 0.1144, None),
    (12.3153, 0.23, 1.67),
    (7.8052, 0.1627, None),  # 10
    (13.9287, 0.2792, 1.67),
    (11.0809, 0.2173, None),
    (9.9433, 0.3338, 1.55),
    (-2.0721, 0.3779, None),
    (-3.4417, 0.3218, 1.54),  # 15
    (1.7572, 0.2504, None),
    (INF, 0.11, 1.52),
    (INF, 0.5032, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11493733B2/example-6")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
