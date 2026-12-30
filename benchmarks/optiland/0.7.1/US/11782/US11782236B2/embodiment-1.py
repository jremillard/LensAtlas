"""Wide-angle lens, 6 elements, 3.513 mm, f/1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 2.01897

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (88.632, 0.10143, -0.048394, 0.055648, -0.053165, 0.03452, -0.014233, 0.0035874, -0.00050896, 3.087e-05),
    3: (-166.25, 0.10692, 0.057065, -0.24528, 0.51389, -0.64776, 0.51417, -0.2492, 0.067586, -0.0078919),
    5: (-1.4265, 0.06729, -0.24905, 1.0595, -2.7213, 4.4265, -4.5705, 2.8925, -1.0184, 0.15101),
    6: (99.0, 0.0031763, -0.18755, 1.0285, -3.2509, 6.2038, -7.3051, 5.1803, -2.0269, 0.33487),
    7: (54.06, -0.031603, 0.16008, -0.93719, 2.335, -3.169, 2.0888, -0.21297, -0.49945, 0.19908),
    8: (3.1889, 0.076102, -0.49868, 0.40311, 0.062529, 0.22556, -1.2071, 1.3909, -0.67898, 0.12549),
    9: (30.666, -0.12814, 0.33772, -2.6598, 6.6785, -8.6944, 6.4774, -2.7508, 0.61532, -0.056168),
    10: (-88.54, -0.10289, 0.27691, -0.90678, 1.4257, -1.3174, 0.76081, -0.26795, 0.052356, -0.0043328),
    11: (31.176, -0.090721, 0.2614, -0.52954, 0.47007, -0.18902, 0.024444, 0.0059691, -0.002267, 0.00020689),
    12: (-3.2972, -0.064964, -0.027145, 0.087745, -0.097667, 0.059825, -0.020324, 0.0038441, -0.00038107, 1.5478e-05),
    13: (-40.058, -0.028455, -0.045141, 0.041655, -0.017726, 0.0044041, -0.00066158, 5.8991e-05, -2.8707e-06, 5.8635e-08),
    14: (-4.4183, -0.047365, 0.013171, -0.0021766, 0.00011851, 2.1573e-05, -4.9368e-06, 4.3344e-07, -1.8387e-08, 3.0755e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -1.111, None),  # 1
    (-17.279, 0.248, 1.5444),
    (50.226, 0.863, None),
    (INF, -0.182, None),  # 4: stop
    (2.406, 0.565, 1.5444),  # 5
    (-20925.533, 0.511, None),
    (-10.146, 0.496, 1.5444),
    (-3.406, 0.046, None),
    (-9.149, 0.407, 1.661),
    (6.535, 0.144, None),  # 10
    (-10.251, 1.313, 1.5444),
    (-0.936, 0.182, None),
    (15.939, 0.577, 1.5385),
    (0.943, 0.71, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.477, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11782236B2/embodiment-1")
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
lens = build(ROWS, angle=48.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
