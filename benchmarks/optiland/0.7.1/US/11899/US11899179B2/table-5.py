"""Wide-angle lens, 6 elements, 3.42 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.07843

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (21.0208, 0.0009048, -2.4392e-05, 3.5001e-07, -2.7318e-09, 1.125e-11, -2.0453e-14, 9.0851e-18),
    2: (-2.7747, 0.00587, -0.00036778, 3.3086e-05, -1.8673e-06, 5.7586e-08, -9.0463e-10, 5.6452e-12),
    3: (-0.7004, -0.0026456, 0.00034368, -2.4306e-06, -1.7703e-06, 1.7221e-07, -8.1502e-09, 1.4308e-10),
    4: (1.4391, -0.0017102, 0.0010689, -0.00013806, 2.0603e-05, -2.665e-06, 2.0907e-07, -7.1244e-09),
    6: (-68.8351, 0.0030813, -0.0015324, 2.9677e-05, 0.00062489, -0.00047013, 0.00014358, -1.7467e-05),
    7: (-8.8807, -0.0082429, -0.00010869, -4.8391e-05, 0.00011366, -2.7339e-05, 2.9368e-06, -1.4138e-07),
    8: (-57.034, -0.0036309, 0.00018744, -0.00019896, 8.5442e-05, -1.3572e-05, 1.0117e-06, -3.0971e-08),
    9: (-2.3263, -0.0042239, 0.0014845, -0.00065747, 0.00013483, -1.642e-05, 1.1006e-06, -3.0616e-08),
    10: (-1.8507, -0.0033072, 7.7003e-05, -0.00034012, 0.00010513, -1.4429e-05, 9.0721e-07, -2.1282e-08),
    11: (37.1754, 0.0014994, -0.0014297, 0.00025528, -2.3517e-05, 1.2239e-06, -3.4143e-08, 3.9766e-10),
    12: (0.0957, -0.00038373, -0.00012961, -2.1993e-06, 6.4726e-07, -2.6859e-08, 4.6843e-10, -3.1084e-12),
    13: (-16.9047, 0.0024084, -0.00023427, 5.6641e-06, 1.7745e-07, -1.4691e-08, 3.3348e-10, -2.5928e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (58.492, 0.6, 1.54),  # 1
    (3.1332, 4.9133, None),
    (5.1628, 1.9259, 1.65),
    (7.3838, 2.8842, None),
    (INF, 0.2826, None),  # 5
    (11.833, 2.0455, 1.55),
    (-7.0764, 0.2105, None),
    (26.9846, 2.6513, 1.57),
    (-3.3227, 0.05, None),
    (-5.9619, 0.8, 1.67),  # 10
    (30.6037, 1.3905, None),
    (8.3264, 1.8443, 1.54),
    (7.5645, 0.7368, None),
    (INF, 0.3, 1.52),
    (INF, 1.37, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11899179B2/table-5")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=70.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
