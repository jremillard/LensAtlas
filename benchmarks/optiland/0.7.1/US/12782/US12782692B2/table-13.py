"""Wide-angle lens, 6 elements, 2.371 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.04912

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (11.6674, 0.049374, -0.031856, 0.0099539, -0.0018999, 0.00023537, -1.9054e-05, 9.7372e-07, -2.8522e-08, 3.6478e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.289216, 0.082996, -0.015328, -0.086779, 0.10499, -0.071347, 0.032278, -0.0091672, 0.0014307, -9.2429e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-7.6895, 0.067179, -0.010586, -0.047812, 0.089068, -0.088323, 0.058248, -0.025646, 0.00701, -0.0010577, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (8.34496, 0.065751, 0.012034, -0.073973, 0.14261, -0.14872, 0.10181, -0.046746, 0.012637, -0.0014627, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-35.3181, 0.0136, -0.0035085, 0.00011177, 0.0010289, -0.00084782, 0.00034571, -7.9457e-05, 9.816e-06, 5.14e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-3.77715, -0.10458, 0.048279, 0.0044595, -0.02067, 0.012145, -0.0035901, 0.00059965, -5.4487e-05, 2.1351e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-3.77715, -0.10458, 0.048279, 0.0044595, -0.02067, 0.012145, -0.0035901, 0.00059965, -5.4487e-05, 2.1351e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-62.1346, -0.056764, 0.034173, -0.013462, 0.0038853, -0.00086099, 0.00014594, -1.7226e-05, 1.2135e-06, -3.7656e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-7.03185, 0.049247, -0.06654, 0.042161, -0.017554, 0.0047178, -0.00072317, 2.3412e-05, 1.3512e-05, -2.6861e-06, 1.93328e-07, 1.78768e-09, -1.22261e-09, 7.63165e-11, -1.61042e-12),
    14: (-4.32149, 0.0014885, -0.004829, -0.0049338, 0.0083461, -0.0056241, 0.0023082, -0.00064172, 0.00012579, -1.7614e-05, 1.75372e-06, -1.21345e-07, 5.54785e-09, -1.50678e-10, 1.84044e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -3.47, None),  # 1
    (13.047, 0.766, 1.5362),
    (1.814, 0.893, None),
    (16.062, 0.414, 1.6613),
    (7.939, 1.397, None),  # 5
    (INF, 0.111, None),  # 6: stop
    (141.852, 1.692, 1.7292),
    (-2.856, 0.856, None),
    (6.758, 2.482, 1.5362),
    (-2.73, 0.005, None),  # 10
    (-2.73, 1.506, 1.6613),
    (5.181, 0.658, None),
    (1.596, 1.052, 1.5362),
    (6.905, 0.393, None),
    (INF, 0.3, 1.5168),  # 15
    (INF, 0.07, None),
    (INF, 0.4, 1.5168),
    (INF, 0.314, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12782692B2/table-13")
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
lens = build(ROWS, angle=66.515)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
