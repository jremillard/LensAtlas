"""Wide-angle lens, 7 elements, 1.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.079  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-33.2746, 0.091941, -0.05401, 0.024604, -0.00804, 0.001854, -0.00029, 3.04e-05, -1.8e-06, 4.93e-08),
    2: (8.3754, 0.33143, -0.32301, 0.29362, -0.26345, 0.24753, -0.16814, 0.05653, -0.00437, -0.00116),
    3: (-13.2285, 0.044511, -0.32783, 1.0827, -1.9658, 2.1242, -1.4069, 0.56308, -0.12546, 0.011964),
    4: (86.1223, -0.08139, 0.60891, -1.5766, 1.89, -0.73163, -0.64118, 0.84977, -0.36464, 0.057133),
    5: (1.5906, -0.03344, 0.87858, -2.9289, 5.5353, -8.6919, 14.298, -17.868, 12.491, -3.7407),
    6: (3.4391, 0.16524, 0.13488, 0.33435, -3.5216, 16.469, -21.297, -19.955, 82.108, -68.614),
    8: (-0.1335, 0.067548, -0.53872, 7.6805, -66.025, 354.21, -1213.9, 2575.9, -3074.1, 1573.2),
    9: (1.3913, -0.45102, 0.6193, -0.52501, -0.99413, -3.9873, 40.924, -110.13, 135.74, -65.709),
    10: (38.7377, -0.84398, 0.94577, -1.6324, 7.5445, -38.453, 110.44, -179.33, 167.36, -70.984),
    11: (-23.1952, -0.36703, -0.06197, 3.3319, -11.483, 19.305, -17.142, 6.9545, -0.07942, -0.57354),
    12: (-27.6339, -0.1895, -0.20589, 3.7736, -14.025, 27.366, -31.505, 21.631, -8.232, 1.3401),
    13: (-0.1195, -0.11528, 0.50725, -0.84716, 1.0441, -0.81043, 0.32509, 0.002241, -0.05161, 0.012961),
    14: (-5.7551, -0.36732, 0.027287, 0.55595, -0.97819, 0.88791, -0.48589, 0.15942, -0.02863, 0.002153),
    15: (-2.9852, -0.36786, 0.4499, -0.38641, 0.22684, -0.09034, 0.023881, -0.004, 0.000385, -1.6e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.9732, 0.9189, 1.54),  # 1
    (4.4821, 0.6814, None),
    (15.6324, 0.4092, 1.65),
    (17.1342, 0.0113, None),
    (1.6621, 0.449, 1.65),  # 5
    (2.1259, 0.3708, None),
    (INF, 0.0817, None),
    (2.1972, 0.7117, 1.55),
    (-2.1641, 0.1535, None),
    (-7.3957, 0.3286, 1.67),  # 10
    (2.1486, 0.0089, None),
    (2.9991, 0.8764, 1.55),
    (-1.5117, 0.5984, None),
    (1.0128, 0.3533, 1.54),
    (0.6794, 0.3913, None),  # 15
    (INF, 0.3, 1.52),
    (INF, 0.1104, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11874439B2/table-3")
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
