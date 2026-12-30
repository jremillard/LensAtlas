"""Miniature camera lens, 7 elements, 4.24 mm, f/1.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.7962, 0.031815, -0.010304, 0.023436, -0.0371, 0.031027, -0.01506, 0.0036816, -0.00033912, 0.0),
    2: (-19.7533, 0.05166, -0.029606, -0.0058208, 0.00080132, -0.0091835, 0.015572, -0.0075904, 0.0012197, 0.0),
    3: (-6.1429, -0.056612, 0.070791, -0.11791, 0.11695, -0.082723, 0.045156, -0.014899, 0.0020488, 0.0),
    4: (-4.1656, -0.067237, 0.10082, -0.16357, 0.19435, -0.14585, 0.071374, -0.01904, 0.0017514, 0.0),
    5: (0.3735, -0.053132, 0.047346, -0.11351, 0.15878, -0.13286, 0.059562, -0.0075857, -0.001853, 0.0),
    6: (5.0, -0.017317, -0.019763, 0.029531, -0.051333, 0.040373, -0.010477, -0.0021182, 0.00089163, 0.0),
    8: (-80.8475, -0.11284, 0.21558, -1.0334, 2.7748, -4.5968, 4.7754, -2.9994, 1.0409, -0.15397),
    9: (-85.8726, -0.13293, 0.23729, -0.67561, 1.1239, -1.2111, 0.8719, -0.38851, 0.09461, -0.0095469),
    10: (-13.1665, -0.10916, 0.22061, -0.26537, 0.092332, 0.067617, -0.087982, 0.045372, -0.01304, 0.0016692),
    11: (-3.12, -0.13171, 0.0099427, 0.29318, -0.5148, 0.43184, -0.20628, 0.057313, -0.0086643, 0.00055333),
    12: (-2.7326, 0.034764, -0.40438, 0.53891, -0.44897, 0.23874, -0.079475, 0.015968, -0.0017467, 7.7659e-05),
    13: (-37.7572, 0.22981, -0.48997, 0.4786, -0.31048, 0.13575, -0.038757, 0.0068524, -0.00067593, 2.8296e-05),
    14: (-99.0, -0.21915, 0.088856, -0.01496, 0.00095811, -7.0391e-07, 6.8428e-06, -1.6131e-06, 6.2754e-08, 1.8645e-09),
    15: (-11.2776, -0.12144, 0.056643, -0.019252, 0.0050012, -0.00098372, 0.00012934, -9.8141e-06, 3.5013e-07, -3.2124e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.9387, 0.6732, 1.55),  # 1
    (4.3136, 0.0803, None),
    (3.0455, 0.25, 1.67),
    (1.82, 0.153, None),
    (2.4037, 0.5941, 1.55),  # 5
    (-1220.416, -0.0005, None),
    (INF, 0.4772, None),
    (-78.0063, 0.28, 1.67),
    (19.4262, 0.1647, None),
    (13.0673, 0.3, 1.65),  # 10
    (14.9942, 0.1689, None),
    (3.3728, 0.3796, 1.55),
    (42.1845, 0.2966, None),
    (38.5224, 0.4, 1.54),
    (1.7573, 0.2048, None),  # 15
    (INF, 0.11, 1.52),
    (INF, 0.55, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11307387B2/table-4")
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
