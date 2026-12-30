"""Wide-angle lens, 6 elements, 2.946 mm, f/2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.1463

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-10.0, 0.0561175, -0.015038, 0.00288552, -0.000303416, 1.31367e-05),
    2: (7.71923, 0.105704, -0.00369317, 0.00064934, -0.00228333, 0.00305181),
    4: (0.0, -0.0733122, -0.0356565, -0.0121429, -0.0518042, 0.0),
    5: (0.0, -0.0655551, -0.0251965, 0.0167314, -0.0280733, 0.0),
    6: (0.0, -0.0213289, 0.00616056, -0.0017139, -0.000921731, 0.0),
    7: (0.0, -0.0223579, -0.00414788, 0.00577057, -0.00159222, 0.0),
    8: (-1.82227, -0.0259014, 0.0324122, -0.00767586, 0.000803138, 0.0),
    9: (-0.548902, 0.0792887, -0.00705805, 0.00342842, -0.000261252, 0.0),
    10: (3.72147, 0.0282999, -0.0144233, 0.00108416, -7.23917e-06, 0.0),
    11: (-7.25742, 0.119414, -0.0425677, 0.0068646, -0.000617852, 2.34147e-05),
    12: (-0.837208, -0.066871, 0.00203052, 0.000855185, -0.000124435, 4.782e-06),
    13: (-3.30201, -0.0343016, 0.0042815, -0.000261852, 7.9805e-06, -1.68955e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.658, 0.5, 1.53504),  # 1
    (-30.836, 0.7, None),
    (INF, 0.13, None),
    (-9.207, 0.69, 1.53504),
    (-1.993, 0.36, None),  # 5
    (7.4, 1.25, 1.53504),
    (-2.336, 0.29, None),
    (-0.914, 0.4, 1.6707),
    (-1.482, 0.1, None),
    (5.701, 0.78, 1.53504),  # 10
    (-5.993, 0.08, None),
    (2.111, 0.6, 1.6707),
    (1.244, 0.72, None),
    (INF, 0.5, 1.51633),
    (INF, 0.4, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12782681B2/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
lens = build(ROWS, angle=52.75)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
