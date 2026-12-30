"""Wide-angle lens, 6 elements, 2.594 mm, f/2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.950183

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (12.1971, 0.049787, -0.031845, 0.0099541, -0.0018999, 0.00023537, -1.9054e-05, 9.7371e-07, -2.8525e-08, 3.6471e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.378179, 0.084161, -0.015454, -0.086956, 0.10499, -0.071357, 0.032277, -0.0091674, 0.0014306, -9.2371e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-23.1875, 0.066425, -0.010768, -0.047803, 0.089075, -0.088325, 0.058248, -0.025646, 0.00701, -0.0010577, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (5.83671, 0.065441, 0.011539, -0.074223, 0.14335, -0.14901, 0.10176, -0.046745, 0.012647, -0.0014621, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-29.8016, 0.014423, -0.0034517, 0.00012096, 0.0010317, -0.00084751, 0.00034573, -7.9461e-05, 9.8233e-06, -5.1127e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-3.13767, -0.10094, 0.048308, 0.0044868, -0.020684, 0.012146, -0.0035902, 0.00059962, -5.4509e-05, 2.1323e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-3.13767, -0.10094, 0.048308, 0.0044868, -0.020684, 0.012146, -0.0035902, 0.00059962, -5.4509e-05, 2.1323e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-88.0311, -0.057789, 0.034148, -0.013456, 0.0038861, -0.00086115, 0.00014594, -1.7226e-05, 1.2135e-06, -3.7658e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-8.2355, 0.049588, -0.066531, 0.042162, -0.017554, 0.0047179, -0.00072317, 2.3412e-05, 1.3512e-05, -2.6861e-06, 1.9333e-07, 1.7877e-09, -1.2226e-09, 7.6317e-11, -1.6104e-12),
    14: (-5.78626, 0.001313, -0.0047914, -0.0049294, 0.0083461, -0.0056241, 0.0023082, -0.00064172, 0.00012579, -1.7614e-05, 1.7537e-06, -1.2135e-07, 5.5478e-09, -1.5068e-10, 1.8404e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -3.259, None),  # 1
    (14.185, 0.669, 1.5362),
    (1.78, 0.831, None),
    (14.292, 0.413, 1.6613),
    (9.076, 1.346, None),  # 5
    (INF, 0.104, None),  # 6: stop
    (175.132, 1.668, 1.661),
    (-2.883, 0.955, None),
    (6.477, 2.225, 1.5362),
    (-2.653, 0.005, None),  # 10
    (-2.653, 1.024, 1.6613),
    (10.516, 0.8, None),
    (1.949, 0.936, 1.5362),
    (5.14, 0.383, None),
    (INF, 0.3, 1.5168),  # 15
    (INF, 0.049, None),
    (INF, 0.4, 1.5168),
    (INF, 1.113, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12782692B2/table-21")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
lens = build(ROWS, angle=67.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
