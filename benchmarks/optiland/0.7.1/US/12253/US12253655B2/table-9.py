"""Miniature camera lens, 5 elements, 6.93 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.808, 0.0315, -0.00094, 0.00505, -0.00842, 0.00931, -0.00647, 0.00272, -0.00064, 6e-05),
    2: (-77.87, -0.05395, 0.1062, -0.1453, 0.1612, -0.1412, 0.09046, -0.03878, 0.00981, -0.0011),
    3: (-86.08, -0.09688, 0.2035, -0.2729, 0.3253, -0.3276, 0.2589, -0.1423, 0.04687, -0.00687),
    4: (-5.455, -0.05019, 0.1654, -0.2699, 0.6022, -1.19, 1.732, -1.597, 0.8293, -0.1822),
    5: (-20.48, 0.02534, -0.00227, -0.1132, 0.3384, -0.5631, 0.5829, -0.3562, 0.1151, -0.01509),
    6: (-58.75, 0.07911, -0.02146, -0.03933, 0.1125, -0.144, 0.1028, -0.03639, 0.00111, 0.00182),
    7: (17.51, 0.01194, -0.01072, -0.04892, 0.08226, -0.07207, 0.03966, -0.01405, 0.00291, -0.00026),
    8: (-2.407, 0.07588, -0.04397, -0.08105, 0.1314, -0.0918, 0.03856, -0.01064, 0.00182, -0.00014),
    9: (-0.6536, 0.2007, -0.2252, 0.09016, -0.01925, 0.02997, -0.02848, 0.01131, -0.00204, 0.00014),
    10: (8.785, 0.1215, -0.1456, 0.04735, 0.01922, -0.02174, 0.00821, -0.00167, 0.00019, -1e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.911, 1.292, 1.54),  # 1
    (-7.298, 0.161, None),
    (-36.028, 0.344, 1.66),
    (3.566, 0.45, None),
    (-5.315, 0.36, 1.54),  # 5
    (12.885, 1.805, None),
    (7.396, 0.5, 1.66),
    (-12.325, 0.4, None),
    (-2.627, 0.45, 1.54),
    (-8.671, 0.365, None),  # 10
    (INF, 0.11, None),
    (INF, 0.345, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12253655B2/table-9")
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
