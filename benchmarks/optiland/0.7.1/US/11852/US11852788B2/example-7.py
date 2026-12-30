"""Wide-angle lens, 5 elements, 3.08 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.213903, -0.3079895, 1.278742, -3.88968, 7.713419, -9.740196, 7.543835, -3.276096, 0.6084028),
    2: (0.0, 0.3395059, -0.07970117, 2.917661, -27.21355, 136.4405, -392.1863, 657.5863, -597.3441, 225.1713),
    4: (0.0, 0.02684822, -0.04257243, -0.1022467, 0.2411828, 1.126554, -12.59215, 37.44105, -51.19157, 27.06209),
    5: (1.267632, 0.07401817, -0.2026275, 1.250633, -6.096812, 17.37294, -31.56932, 34.9532, -21.29872, 5.387432),
    6: (0.0, -0.182923, 0.5131342, -2.191481, 7.205521, -15.81965, 21.68884, -17.93471, 8.185701, -1.576352),
    7: (0.0, -0.2195474, 0.2642968, -0.5144172, 1.193623, -2.188386, 2.50404, -1.690061, 0.6159588, -0.09282166),
    8: (0.0, 0.05684567, -0.002492397, -0.1008036, 0.2123322, -0.1906889, 0.05541955, 0.02967504, -0.02572142, 0.005218491),
    9: (-4.190637, -0.05383961, 0.04198172, -0.106177, 0.1646341, -0.1306256, 0.0557793, -0.01117136, 0.000454839, 9.28006e-05),
    10: (0.0, 0.1328738, -0.2047555, 0.03416908, 0.1079897, -0.1473557, 0.1046204, -0.04581053, 0.01123133, -0.001142842),
    11: (0.0, 0.2405141, -0.3879665, 0.2565473, -0.09479158, 0.01977862, -0.001960759, -3.991287e-06, 1.710344e-05, -9.956979e-07),
    12: (-21.9635, -0.1005849, -0.1201512, 0.1575916, -0.07847617, 0.02195509, -0.003738695, 0.0003856542, -2.22231e-05, 5.503915e-07),
    13: (-4.776088, -0.1421309, 0.06732585, -0.01622959, 0.001006612, 0.000424374, -0.0001175789, 1.329198e-05, -7.320897e-07, 1.61065e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.3907, 0.3275, 1.544),  # 1
    (2.171, 0.4263, None),
    (INF, 0.0451, None),
    (20.0574, 0.6538, 1.544),
    (-1.6757, 0.0302, None),  # 5
    (3.5011, 0.3, 1.671),
    (1.9762, 0.2669, None),
    (20.0378, 1.5213, 1.535),
    (-1.5601, 0.2197, None),
    (INF, 0.4098, 1.671),  # 10
    (INF, 0.1508, None),
    (3.9826, 0.58, 1.614),
    (1.1894, 0.6, None),
    (INF, 0.21, 1.517),
    (INF, 0.3581, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11852788B2/example-7")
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
