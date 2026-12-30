"""Wide-angle lens, 7 elements, 5.326 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 3.22788

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-271.92, 0.006926, -0.0010232, 9.1912e-05, -5.5738e-06, 2.0963e-07, -4.1211e-09, 2.839e-11),
    3: (-0.64343, 0.010645, -0.00093412, -3.0629e-05, 2.2082e-05, -2.9537e-06, 1.8306e-07, -4.463e-09),
    13: (5.2736, 0.00080103, -3.1745e-05, 6.1228e-06, -3.8238e-07, 4.6893e-09, 2.9269e-10, -8.8562e-12),
    14: (-17.724, -0.00025498, 0.00023686, -3.1754e-06, 2.1222e-07, -1.3147e-08, 7.144e-11, 2.2249e-12),
    15: (-3.2658, -0.0086377, 0.00070067, -3.6621e-05, 1.6002e-06, -5.0348e-08, 6.764e-10, -4.8045e-13),
    16: (-2.806, -0.0070854, 0.00057252, -3.2595e-05, 1.4011e-06, -3.8503e-08, 2.9401e-10, 4.8272e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -7.457, None),  # 1
    (-22.268, 0.608, 1.7738),
    (9.873, 2.293, None),
    (-8.701, 4.743, 1.497),
    (-7.87, -0.187, None),  # 5
    (INF, 0.3, None),  # 6: stop
    (10.088, 1.236, 1.6131),
    (-19.402, 3.861, None),
    (9.613, 2.188, 1.497),
    (-7.0, 0.0, None),  # 10
    (-7.0, 0.359, 1.7283),
    (19.0, 0.766, None),
    (12.925, 3.8, 1.5831),
    (-3.718, 0.077, None),
    (1.935, 0.349, 1.8514),  # 15
    (1.342, 2.214, None),
    (INF, 0.9, 1.5168),
    (INF, 0.44, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12687701B2/embodiment-4")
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
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
lens = build(ROWS, angle=55.87)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
