"""Wide-angle lens, 7 elements, 3.36 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (18.0703, 0.086372, -0.036093, 0.014961, -0.004454, 0.0006913, 3.0147e-06, -2.043e-05, 3.1818e-06, -1.6617e-07),
    2: (-87.4559, 0.12978, -0.088215, 0.068728, -0.046631, 0.020414, -0.0055352, 0.0009127, -8.458e-05, 3.3917e-06),
    3: (4.0484, 0.031737, -0.14463, 0.27588, -0.55456, 0.76798, -0.66301, 0.34981, -0.10351, 0.01313),
    4: (2.589, -0.0044962, 0.3637, -2.6955, 10.388, -24.366, 35.644, -31.463, 15.223, -3.0491),
    6: (18.5606, -0.0096047, 0.015105, -0.30786, 1.5653, -5.0882, 10.308, -12.502, 8.2147, -2.2137),
    7: (-0.0022, -0.037276, -0.031262, 0.34487, -1.1106, 1.9735, -2.2051, 1.5332, -0.60692, 0.10408),
    8: (18.1336, -0.097885, 0.036461, 0.032244, -0.083157, 0.064472, -0.01665, -0.0046791, 0.0034677, -0.00053148),
    9: (0.0109, -0.059946, -0.010074, 0.056776, -0.062353, 0.037692, -0.013645, 0.0028889, -0.0003216, 1.369e-05),
    10: (0.2162, 0.014882, -0.055318, 0.15609, -0.31119, 0.40677, -0.36213, 0.22537, -0.097595, 0.028606),
    11: (-0.0858, -0.21564, -0.03845, 0.26515, -0.46341, 0.51027, -0.38695, 0.20629, -0.07707, 0.019747),
    12: (-1.0003, -0.13408, 0.078496, -0.040093, 0.016541, -0.0056344, 0.0014804, -0.00027914, 3.6141e-05, -3.105e-06),
    13: (-1.0181, 0.20797, -0.11332, 0.05596, -0.020521, 0.005116, -0.00086364, 9.9137e-05, -7.6728e-06, 3.8849e-07),
    14: (-0.9186, -0.0041724, -0.10639, 0.062671, -0.017591, 0.0027631, -0.00022741, 3.0708e-06, 1.3379e-06, -1.4736e-07),
    15: (-0.9965, -0.20257, 0.06918, -0.020596, 0.0052071, -0.0010207, 0.00014558, -1.4693e-05, 1.0313e-06, -4.9079e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-12.8012, 0.4595, 1.54),  # 1
    (-80.0, 0.5179, None),
    (4.6078, 0.2689, 1.57),
    (3.6647, 0.288, None),
    (INF, 0.0105, None),  # 5
    (19.012, 0.9549, 1.54),
    (-1.8556, 0.0615, None),
    (8.4007, 0.373, 1.67),
    (3.2164, 0.5874, None),
    (-4.0255, 0.6326, 1.54),  # 10
    (2.6112, 0.0422, None),
    (1.5316, 1.185, 1.55),
    (-1.7844, 0.2893, None),
    (2.6717, 0.6131, 1.65),
    (1.1035, 0.6064, None),  # 15
    (INF, 0.21, 1.51),
    (INF, 0.6814, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12140735B2/table-5")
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
