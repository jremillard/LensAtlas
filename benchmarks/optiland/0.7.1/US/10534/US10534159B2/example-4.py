"""Miniature camera lens, 5 elements, 3.94 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.1331929, -0.007406893, 0.0486986, -0.1271009, 0.1886037, -0.1064687, 0.0, 0.0),
    3: (0.0, -0.1223079, 0.6573795, -1.406402, 1.625268, -1.117391, 0.2885026, 0.0),
    4: (0.0, -0.2661013, 1.081374, -2.384345, 3.086008, -2.456565, 0.7890511, 0.0),
    5: (-4.417535, -0.08921235, 0.5942282, -1.189847, 1.671301, -1.383115, 0.4823689, 0.0),
    6: (-55.87153, -0.1330128, -0.0774422, 0.7326895, -2.016916, 2.924332, -1.871009, 0.410949),
    7: (0.0, -0.1310891, 0.06393981, -0.08582862, 0.2910997, -0.5158262, 0.4291705, -0.1251168),
    8: (11.90808, -0.01140316, -0.1741907, 0.6356653, -0.7354409, 0.431378, -0.13416, 0.01743705),
    9: (-0.03467282, -0.02210608, -0.05051655, 0.08090235, 0.141204, -0.1880276, 0.07536115, -0.01035489),
    10: (0.0, 0.3011473, -0.73439, 0.6084051, -0.208789, -0.009347526, 0.02289223, -0.003895511),
    11: (0.0, 0.3587274, -0.8280315, 0.7610212, -0.3811159, 0.1055052, -0.0155094, 0.0009154615),
    12: (-0.8102644, -0.5803582, 0.3878251, -0.157427, 0.04112961, -0.006624586, 0.000592535, -2.241043e-05),
    13: (-5.5241, -0.2712977, 0.2128997, -0.1001997, 0.02783579, -0.004491767, 0.0003888473, -1.355423e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.2677, None),  # 1
    (1.5238, 0.587, 1.544),
    (18.1544, 0.0461, None),
    (3.8581, 0.205, 1.65),
    (1.8245, 0.3089, None),  # 5
    (16.0658, 0.3722, 1.65),
    (17.1882, 0.2001, None),
    (-6.5231, 0.4574, 1.535),
    (-2.2054, 0.4976, None),
    (INF, 0.2803, 1.65),  # 10
    (INF, 0.1009, None),
    (1.8717, 0.4335, 1.535),
    (0.9874, 0.5, None),
    (INF, 0.21, 1.535),
    (INF, 0.4025, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10534159B2/example-4")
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
