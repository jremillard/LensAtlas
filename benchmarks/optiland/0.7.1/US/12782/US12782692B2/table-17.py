"""Wide-angle lens, 6 elements, 2.269 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.00398

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (12.1843, 0.049538, -0.031834, 0.0099545, -0.0018999, 0.00023537, -1.9053e-05, 9.7372e-07, -2.8523e-08, 3.6484e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.371834, 0.084813, -0.015179, -0.086913, 0.10499, -0.071355, 0.032276, -0.0091674, 0.0014306, -9.2367e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-11.6012, 0.066858, -0.01074, -0.047781, 0.089083, -0.088323, 0.058249, -0.025646, 0.0070099, -0.0010577, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (3.87118, 0.064872, 0.012099, -0.074385, 0.14355, -0.14889, 0.10175, -0.046749, 0.01264, -0.0014625, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-23.4985, 0.015664, -0.0032755, 0.00012633, 0.0010295, -0.00084802, 0.00034571, -7.9446e-05, 9.8293e-06, -5.0962e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-2.7069, -0.10196, 0.04827, 0.0044849, -0.020685, 0.012146, -0.0035902, 0.00059962, -5.4508e-05, 2.1328e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-2.7069, -0.10196, 0.04827, 0.0044849, -0.020685, 0.012146, -0.0035902, 0.00059962, -5.4508e-05, 2.1328e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-44.5038, -0.057512, 0.034163, -0.013455, 0.0038863, -0.00086115, 0.00014594, -1.7226e-05, 1.2136e-06, -3.7653e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-8.74489, 0.048839, -0.066597, 0.042159, -0.017554, 0.0047179, -0.00072317, 2.3412e-05, 1.3512e-05, -2.6861e-06, 1.9333e-07, 1.7876e-09, -1.2226e-09, 7.6317e-11, -1.6102e-12),
    14: (-4.32902, 0.0021411, -0.0047178, -0.0049261, 0.0083461, -0.0056242, 0.0023082, -0.00064172, 0.00012579, -1.7614e-05, 1.7537e-06, -1.2135e-07, 5.5478e-09, -1.5068e-10, 1.8404e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -3.116, None),  # 1
    (14.56, 0.647, 1.5362),
    (1.776, 0.806, None),
    (12.541, 0.39, 1.6613),
    (8.575, 1.273, None),  # 5
    (INF, 0.072, None),  # 6: stop
    (36.471, 1.597, 1.7292),
    (-3.143, 1.102, None),
    (5.415, 1.516, 1.5362),
    (-3.753, 0.005, None),  # 10
    (-3.753, 0.506, 1.6613),
    (79.71, 1.014, None),
    (2.032, 0.825, 1.5362),
    (3.587, 0.494, None),
    (INF, 0.3, 1.5168),  # 15
    (INF, 0.049, None),
    (INF, 0.4, 1.5168),
    (INF, 0.545, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12782692B2/table-17")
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
lens = build(ROWS, angle=83.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
