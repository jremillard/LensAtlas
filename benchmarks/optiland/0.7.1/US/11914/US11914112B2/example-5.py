"""Miniature camera lens, 6 elements, 4.76 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-0.9311609, -0.01043291, 0.01760371, -0.06196434, 0.08610647, -0.07314912, 0.03526153, -0.008731976, 0.0008605784),
    3: (-20.04452, 0.001238831, -0.07350352, 0.05793895, 0.002537194, -0.03107975, 0.02194658, -0.006681762, 0.0007630071),
    4: (-10.57112, -0.00884578, 0.001083043, -0.07314596, 0.1812188, -0.1697033, 0.0829718, -0.02100862, 0.002104444),
    5: (0.0, -0.09385266, 0.07936406, 0.1567054, -0.4482735, 0.4437367, -0.2197256, 0.05453989, -0.005420723),
    6: (0.0, -0.08045074, 0.1303157, 0.09301032, -0.4181145, 0.4374108, -0.2119925, 0.04863138, -0.004036541),
    7: (1.020403, -0.03033634, 0.1518297, -0.2867581, 0.4400089, -0.4932727, 0.3551165, -0.1410168, 0.02389119),
    8: (0.8684539, -0.1023699, 0.1188053, -0.3363288, 0.5239835, -0.4618569, 0.2113834, -0.03880001, 0.0),
    9: (-0.1760353, -0.08975278, 0.1089459, -0.2698296, 0.3376063, -0.2373344, 0.08748526, 0.0, 0.0),
    10: (2.43182, -0.001177294, 0.06921396, -0.1023216, 0.0601175, -0.02090785, 0.004062427, 0.0, 0.0),
    11: (-5.502702, 0.0005563313, 0.04120378, -0.07059317, 0.04427337, -0.01314158, 0.001817732, 0.0, 0.0),
    12: (0.0, 0.05603432, -0.07511613, 0.009001608, 0.007188733, -0.003052976, 0.0005098394, 0.0, 0.0),
    13: (0.0, 0.04167721, -0.06755624, 0.02652477, -0.005476707, 0.0006147975, -2.885454e-05, 0.0, 0.0),
    14: (5.020961, -0.2218884, 0.102076, -0.02507987, 0.003778383, -0.0003514367, 1.873152e-05, 0.0, 0.0),
    15: (-8.793187, -0.1034744, 0.04549483, -0.01233487, 0.002086271, -0.0002197373, 1.31201e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.3958, None),  # 1
    (2.0544, 0.5289, 1.544),
    (3.1312, 0.1106, None),
    (2.7939, 0.6978, 1.544),
    (28.0294, 0.03, None),  # 5
    (18.385, 0.22, 1.671),
    (4.149, 0.3872, None),
    (5.2473, 0.2966, 1.671),
    (7.0627, 0.5131, None),
    (-5.7185, 0.4509, 1.535),  # 10
    (-2.2921, 0.047, None),
    (INF, 0.4646, 1.671),
    (INF, 0.1876, None),
    (8.3938, 0.4981, 1.535),
    (1.672, 0.3, None),  # 15
    (INF, 0.21, 1.517),
    (INF, 0.6637, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11914112B2/example-5")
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
