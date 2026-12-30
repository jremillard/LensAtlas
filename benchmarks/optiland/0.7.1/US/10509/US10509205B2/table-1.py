"""Miniature camera lens, 7 elements, 3.66 mm, f/1.799. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 2.04269

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.82564, 0.023727, -0.041634, 0.074964, -0.097621, 0.062981, -0.012243, -0.0058284),
    3: (43.758, -0.23762, 0.86267, -2.0073, 3.0021, -2.7846, 1.4384, -0.31843),
    4: (-1.4334, -0.26042, 0.67235, -1.3192, 1.9357, -1.8464, 0.98423, -0.22385),
    5: (-0.19295, -0.1811, 0.17694, -0.033004, -0.19672, 0.38248, -0.35077, 0.12369),
    6: (131.4, -0.05831, 0.21426, -0.97899, 2.2591, -3.0411, 2.2281, -0.69559),
    7: (35.111, -1.2903, 6.9505, -20.892, 34.571, -32.029, 15.576, -3.1012),
    8: (27.097, -1.1679, 5.7705, -17.386, 28.791, -26.447, 12.616, -2.435),
    9: (70.176, 0.093695, -0.75355, 0.94546, -0.5303, 0.087611, 0.026628, -0.0078991),
    10: (27.106, 0.33319, -0.76245, 0.80822, -0.4896, 0.16561, -0.027437, 0.0014993),
    12: (-2.3192, -0.093375, -0.11702, 0.11582, -0.0077978, -0.03882, 0.018201, -0.0026177),
    13: (-89.361, 0.13331, -0.34814, 0.29388, -0.12525, 0.024292, -0.0010155, -0.0001615),
    14: (14.452, -0.29043, 0.080955, 0.025085, -0.017309, 0.0035765, -0.00027153, 2.0801e-06),
    15: (-7.408, -0.21381, 0.11645, -0.03988, 0.0085547, -0.0011079, 7.5354e-05, -2.031e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.862, 0.3, 1.544),  # 1
    (INF, 0.199, 1.544),  # 2: stop
    (14.476, 0.045, None),
    (1.682, 0.209, 1.91),
    (1.297, 0.434, None),  # 5
    (104.874, 0.592, 1.544),
    (-6.657, 0.006, None),
    (-9.354, 0.23, 1.64),
    (-11.849, 0.125, None),
    (-104.942, 0.2, 1.64),  # 10
    (-601.005, 0.268, None),
    (1.91, 0.413, 1.544),
    (7.806, 0.62, None),
    (-7.636587, 0.25, 1.535),
    (1.863599, 0.175, None),  # 15
    (INF, 0.21, 1.516),
    (INF, 0.321, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10509205B2/table-1")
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
lens = build(ROWS, angle=37.965)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
