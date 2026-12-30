"""Miniature camera lens, 6 elements, 7.892 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0020191, 0.00020079, -0.0015596, 0.0017851, -0.0013155, 0.00056512, -0.00014446, 1.9878e-05, -1.171e-06),
    2: (-99.0, 0.0083926, -0.0015859, -0.00048268, 0.00022104, -4.0672e-05, 4.5486e-06, -3.1169e-07, 1.1659e-08, -1.7925e-10),
    3: (99.0, 0.013592, 0.0039773, 0.00057664, -0.0038635, 0.0043431, -0.0024583, 0.0008113, -0.00014015, 9.6573e-06),
    4: (3.754, 0.0014918, 0.014667, 0.010899, -0.028632, 0.030584, -0.016883, 0.0037727, 0.00042169, -0.00025819),
    5: (8.4566, 0.011413, 0.070105, -0.084329, 0.07652, -0.054104, 0.027055, -0.0083548, 0.0013588, -8.6578e-05),
    6: (-94.101, -0.017489, 0.080856, -0.09844, 0.094344, -0.082806, 0.05392, -0.022575, 0.0051445, -0.00047221),
    7: (-4.3667, -0.10892, 0.0034802, 0.058425, -0.15807, 0.20773, -0.17125, 0.086576, -0.025079, 0.0032278),
    8: (-99.0, -0.070354, -0.00097664, 0.044498, -0.084124, 0.088048, -0.055811, 0.021077, -0.0042343, 0.00034255),
    9: (-18.726, -0.064304, -0.0012832, 0.0067147, -0.0019156, 0.00019617, 8.2072e-06, -3.5265e-06, 2.792e-07, -7.3811e-09),
    10: (0.34907, -0.061247, 0.0035307, 0.0037955, -0.0022233, 0.0005868, -8.5701e-05, 7.0094e-06, -2.9759e-07, 5.0842e-09),
    11: (99.0, -0.017556, 0.0091994, -0.0037262, 0.00064831, -5.7664e-05, 2.8622e-06, -8.041e-08, 1.198e-09, -7.3731e-12),
    12: (-99.0, -0.028404, 0.0061378, -0.00028229, -0.00029645, 7.7718e-05, -8.7437e-06, 4.4882e-07, -4.773e-09, -2.4922e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.189, 1.387, 1.5267),  # 1
    (-126.026, 0.216, None),
    (26.996, 0.35, 1.5661),
    (9.885, 0.366, None),
    (-4.75, 0.355, 1.6153),  # 5
    (21.362, 0.414, None),
    (15.256, 0.35, 1.67),
    (55.096, 1.477, None),
    (11.82, 0.35, 1.5444),
    (3.876, 0.195, None),  # 10
    (128.087, 0.948, 1.6701),
    (-193.4, 0.25, None),
    (INF, 0.21, 1.5168),
    (INF, 0.621, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11774725B2/embodiment-2")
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
