"""Miniature camera lens, 5 elements, 4.28 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-2.1081476, -0.01968748, -0.007173498, -0.009544655, 0.005074878, -0.0034335776, 0.0, 0.0),
    3: (0.0, -0.1658919, 0.3537262, -0.5351713, 0.3661307, -0.09670061, 0.0, 0.0),
    4: (0.0, -0.1464281, 0.4144379, -0.530487, 0.2074254, 0.06225683, -0.05342522, 0.0),
    5: (-69.29084, -0.06309049, 0.140001, -0.1275706, -0.04069779, 0.07295884, -0.02286493, 0.0),
    6: (10.45556, -0.1924024, 0.1570928, -0.4914867, 0.8935888, -0.9030658, 0.4589625, -0.09007752),
    7: (0.0, -0.1355444, 0.1450521, -0.2649665, 0.2744884, -0.1639022, 0.05470187, -0.007614422),
    8: (-3.892236, -0.06068542, 0.2657478, -0.4106977, 0.3249729, -0.1386872, 0.03099866, -0.002886353),
    9: (-1.938466, -0.03946559, 0.08078422, -0.1175648, 0.08819294, -0.03343953, 0.006446302, -0.0005056244),
    10: (0.0, 0.1706918, -0.1614523, 0.04207507, 0.009213148, -0.008020499, 0.001681096, -0.0001169896),
    11: (0.0, 0.2424001, -0.2537293, 0.1223533, -0.0337054, 0.005332736, -0.0004474849, 1.538052e-05),
    12: (-0.2914147, -0.1350359, 0.02311406, -0.003826427, 0.001336893, -0.0002767996, 2.574756e-05, -8.9308e-07),
    13: (-4.427122, -0.0713591, 0.02072399, -0.003647396, 0.0002992617, -7.23199e-07, -1.462691e-06, 6.654238e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.102, None),  # 1
    (3.2842, 0.818, 1.544),
    (-9.6583, 0.036, None),
    (55.6585, 0.24, 1.65),
    (7.5914, 0.364, None),  # 5
    (5.4823, 0.42, 1.65),
    (4.216, 0.194, None),
    (-5.1126, 0.87, 1.535),
    (-1.513, 0.119, None),
    (INF, 0.375, 1.614),  # 10
    (INF, 0.272, None),
    (2.8088, 0.578, 1.535),
    (1.1439, 0.364, None),
    (INF, 0.21, 1.517),
    (INF, 1.0102, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10534159B2/example-7")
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
