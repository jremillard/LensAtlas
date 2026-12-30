"""Miniature camera lens, 7 elements, 2.924 mm, f/1.894. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 8
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (76.065, 0.0054528, -0.00078589, 0.00011357, -1.2652e-05, 9.791e-07, -5.0326e-08, 1.6447e-09, -3.1196e-11, 2.6406e-13),
    4: (0.51687, 0.0058717, 0.00013346, -0.00066674, 0.00033198, -8.7402e-05, 1.382e-05, -1.3133e-06, 6.9259e-08, -1.5587e-09),
    5: (30.909, -0.0020431, -0.00054167, 0.00028181, -9.3035e-05, 1.8435e-05, -2.2273e-06, 1.5568e-07, -5.4714e-09, 6.547e-11),
    6: (-13.3, -0.0045836, 0.00037617, 3.0104e-05, -3.4863e-05, 1.2526e-05, -2.5415e-06, 3.013e-07, -1.929e-08, 5.1403e-10),
    9: (-674.39, -0.0018841, 0.00032616, -0.00040362, 0.00021824, -6.7578e-05, 1.2801e-05, -1.465e-06, 9.2522e-08, -2.4201e-09),
    10: (15.188, -0.016675, 0.0042449, -0.00048839, -0.00019742, 9.0286e-05, -1.7217e-05, 1.8104e-06, -1.0224e-07, 2.5072e-09),
    11: (15.188, -0.016675, 0.0042449, -0.00048839, -0.00019742, 9.0286e-05, -1.7217e-05, 1.8104e-06, -1.0224e-07, 2.5072e-09),
    12: (-6.0163, -0.0055369, 0.0021198, -0.00059029, 0.00010594, -1.3007e-05, 1.0695e-06, -5.4907e-08, 1.6213e-09, -2.5765e-11),
    13: (-3.5812, -0.0041717, 0.0012999, -0.00024037, 3.3176e-05, -3.4369e-06, 2.486e-07, -1.1681e-08, 3.2693e-10, -4.3994e-12),
    14: (-72.244, -0.0060461, 0.0016317, -0.00030152, 4.2202e-05, -4.1118e-06, 2.6768e-07, -1.1188e-08, 2.7119e-10, -2.856e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.743, 1.33, 1.713),  # 1
    (4.664, 2.293, None),
    (38.602, 0.683, 1.5365),
    (4.49, 2.236, None),
    (-20.765, 5.129, 1.6604),  # 5
    (-7.691, 1.158, None),
    (14.475, 1.515, 1.497),
    (-5.388, 0.065, None),
    (32.48, 2.295, 1.5365),
    (-41.643, 0.0, None),  # 10
    (-41.643, 0.877, 1.6604),
    (3.87, 0.435, None),
    (3.786, 3.736, 1.5365),
    (-10.632, 0.586, None),
    (INF, 0.9, 1.5168),  # 15
    (INF, 3.093, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12687702B2/embodiment-2")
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
