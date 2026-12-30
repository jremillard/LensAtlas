"""Miniature camera lens, 6 elements, 7.50 mm, f/2.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.8859, 0.018723, -0.0067044, 0.022577, -0.03086, 0.024964, -0.011181, 0.0021303, 0.00013022, -8.5148e-05),
    2: (-99.0, -0.011911, 0.033335, -0.051946, 0.063356, -0.053846, 0.027649, -0.0072578, 0.0004708, 0.00010043),
    4: (-98.696, -0.068982, 0.084449, 0.094814, -0.5612, 1.1686, -1.4186, 1.0341, -0.4182, 0.072101),
    5: (-0.1295, -0.079768, 0.34926, -1.5828, 6.9666, -19.97, 36.029, -39.489, 24.027, -6.2183),
    6: (39.0069, -0.0038173, 0.011474, 0.24663, -0.87857, 1.8371, -2.4885, 2.0915, -0.98169, 0.19622),
    7: (72.0831, 0.019259, 0.093306, -0.23591, 0.61611, -1.0894, 1.1979, -0.81082, 0.31153, -0.052238),
    8: (81.2617, -0.032069, -0.025916, 0.077155, -0.074381, 0.044262, -0.016975, 0.0039827, -0.00051426, 2.7865e-05),
    9: (-0.1259, -0.0020003, -0.033974, 0.031853, -0.026558, 0.020466, -0.0091403, 0.0021877, -0.00026539, 1.2877e-05),
    10: (-0.7285, 0.12896, -0.049518, -0.052989, 0.054964, -0.01947, 0.0030446, -0.00011502, -2.1733e-05, 1.9369e-06),
    11: (16.908, 0.0304, 0.02598, -0.063859, 0.04463, -0.017684, 0.0043624, -0.0006514, 5.323e-05, -1.8135e-06),
    12: (-53.209, -0.023534, -0.088547, 0.095668, -0.049717, 0.014207, -0.0022511, 0.00018379, -5.6962e-06, -3.8755e-08),
    13: (-63.6512, -0.012849, -0.084533, 0.077024, -0.036315, 0.01038, -0.0018468, 0.00019938, -1.1912e-05, 3.0094e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.822, 1.0042, 1.55),  # 1
    (-32.9971, 0.2376, None),
    (INF, 0.05, None),
    (23.4296, 0.4, 1.64),
    (2.1606, 0.489, None),  # 5
    (9.3334, 0.4, 1.55),
    (10.3414, 1.048, None),
    (-24.2487, 0.6581, 1.64),
    (-3.9917, 0.1092, None),
    (-2.0686, 0.4, 1.55),  # 10
    (-11.9267, 0.4756, None),
    (3.4173, 0.4197, 1.54),
    (3.6536, 0.4775, None),
    (INF, 0.21, 1.52),
    (INF, 0.6162, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11112584B2/table-10")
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
