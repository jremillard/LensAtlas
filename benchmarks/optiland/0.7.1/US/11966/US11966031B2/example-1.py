"""Zoom lens, 7 elements, 8.01 to 17 mm, f/3.24 to 4.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # object distance, d4, d9, d13
    1: (INF, 5.215, 0.756, 2.301),
    2: (INF, 3.107, 1.599, 3.567),
    3: (INF, 2.566, 2.169, 3.537),
    4: (INF, 2.197, 2.69, 3.385),
    5: (INF, 1.011, 5.637, 1.625),
    6: (800.0, 5.215, 0.849, 2.208),
    7: (800.0, 2.566, 2.379, 3.327),
    8: (800.0, 1.011, 6.141, 1.121),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.0069483, -0.00094555, 0.00037054, -7.1785e-05, 7.168e-06, -1.2294e-07, -7.6234e-09),
    2: (0.0, 0.0017953, 0.0058296, -0.0036874, 0.0020222, -0.0007244, 0.00013611, -9.6556e-06),
    3: (-0.046668, -0.13602, 0.049459, -0.0059319, -0.0037202, 0.0018177, -0.00030993, 1.8823e-05),
    4: (-2.4495, -0.11434, 0.070699, -0.02704, 0.0056055, -0.00033298, -6.8465e-05, 8.6553e-06),
    6: (-0.038198, -0.00037158, -0.000299, 0.00018867, -0.00014603, 3.2116e-05, -3.0296e-06, -4.1621e-07),
    7: (0.04219, 0.028665, -0.010481, 0.0037914, -0.00016302, -0.00027884, 5.9908e-05, -3.4649e-06),
    8: (-0.040376, 0.033217, -0.011393, 0.0061341, -0.0016078, 0.00021273, -2.0221e-05, 1.777e-06),
    9: (1.6959, 0.014047, -0.0015531, 0.0018586, -0.00077938, 0.00021338, -2.7371e-05, 8.6966e-07),
    10: (-1.4509, 0.021733, -0.014535, 0.01133, -0.0068359, 0.0025539, -0.00051877, 4.3569e-05),
    11: (-0.68884, 0.093014, -0.12757, 0.10406, -0.050105, 0.013996, -0.0020805, 0.00012604),
    12: (0.085451, 0.058099, -0.098391, 0.076846, -0.033557, 0.0081904, -0.0010032, 4.4617e-05),
    13: (7.7944, -0.0061146, 0.0055215, -0.0095232, 0.0080821, -0.0034883, 0.00075802, -6.5416e-05),
    14: (28.375, 0.0075021, -0.00068261, -0.00049636, 0.00022693, -2.5907e-05, -4.1564e-06, 7.6968e-07),
    15: (3.6179, 0.0080667, -0.0024163, 0.0014824, -0.00087766, 0.00030322, -5.4214e-05, 3.8366e-06),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (10.9, 1.525, 1.669),  # 1
        (-32.134, 0.387, None),
        (3.834, 0.543, 1.57),
        (1.459, d4, None),
        (INF, -0.287, None),  # 5
        (3.271, 1.499, 1.534),
        (-3.726, 0.075, None),
        (-3.253, 0.937, 1.686),
        (-6.764, d9, None),
        (-11.354, 0.895, 1.639),  # 10
        (5.982, 0.035, None),
        (3.835, 0.949, 1.686),
        (10.489, d13, None),
        (-20.965, 0.745, 1.686),
        (-11.979, 1.0, None),  # 15
        (INF, 0.21, 1.517),
        (INF, 4.213, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11966031B2/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table)
out["f_7"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_7"] = focus(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table)
out["f_8"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_8"] = focus(lens)
print(json.dumps(out))
