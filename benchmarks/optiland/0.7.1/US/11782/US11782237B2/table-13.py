"""Camera lens, 6 elements, 12.813 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 5.20854

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (2.7587, -0.0026926, -4.5843e-05, -0.00020137, 7.6544e-05, -1.5455e-05, 8.7503e-07, 1.8123e-07, -3.2396e-08, 1.5435e-09),
    3: (-3.2503, 0.0066547, -0.0014639, 0.00031547, -0.00013629, 3.8104e-05, -6.6553e-06, 7.4471e-07, -5.0282e-08, 1.5687e-09),
    4: (-31.335, -0.0096287, -0.00168, 0.00197, -0.00099888, 0.00029047, -5.0164e-05, 5.1325e-06, -2.8877e-07, 6.9013e-09),
    5: (-9.709, -0.007564, -0.0022718, 0.0022215, -0.0011296, 0.0003502, -6.6015e-05, 7.4188e-06, -4.5729e-07, 1.188e-08),
    6: (2.6204, 0.034444, -0.009822, 0.0031056, -0.00082513, 0.00017326, -2.6991e-05, 2.8051e-06, -1.6746e-07, 4.2514e-09),
    7: (-105.0, 0.018615, -0.004886, 0.00099566, -5.1951e-05, -2.2362e-05, 4.2186e-06, -2.352e-07, 1.6576e-09, -1.461e-19),
    8: (-99.0, -0.016511, 0.0098276, -0.0030454, 0.00068324, -0.00010575, 9.5521e-06, -3.6583e-07, -1.0375e-10, -2.2756e-20),
    9: (-98.966, -0.018605, 0.010348, -0.0029519, 0.00060613, -8.7176e-05, 7.566e-06, -2.9044e-07, 4.4566e-10, 4.2753e-21),
    11: (6.3285, -0.005169, 0.0021178, -0.00044668, 7.6122e-05, -9.3427e-06, 7.2938e-07, -3.117e-08, 4.2076e-10, 6.0994e-12),
    12: (-11.999, 0.0016365, 0.00013064, 7.3858e-05, -1.2123e-05, 1.657e-06, -1.1103e-07, 2.3112e-09, 0.0, 0.0),
    13: (-4.7854, -0.0035902, 0.0001078, -3.0086e-06, 1.2904e-07, -3.307e-09, 6.0373e-11, -6.7828e-13, 0.0, 0.0),
    14: (-6.4119, -0.002183, 0.00011057, -5.4716e-06, 2.2951e-07, -7.3346e-09, 1.6443e-10, -2.4e-12, 2.0442e-14, -7.6956e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -3.299, None),  # 1
    (10.439, 0.89, 1.5444),
    (-8.027, 0.03, None),
    (8.682, 0.441, 1.64),
    (4.844, 0.206, None),  # 5
    (-9.074, 0.542, 1.5444),
    (-1823.907, 0.218, None),
    (36.174, 0.32, 1.64),
    (21.373, 0.652, None),
    (INF, -0.175, None),  # 10: stop
    (9.219, 1.372, 1.5444),
    (-13.199, 7.105, None),
    (-13.742, 1.658, 1.5444),
    (12.003, 1.34, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11782237B2/table-13")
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
lens = build(ROWS, angle=30.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
