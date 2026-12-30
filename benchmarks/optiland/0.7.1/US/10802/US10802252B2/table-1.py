"""Miniature camera lens, 6 elements, 3.624 mm, f/2.194. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.65554

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.16647, -0.020524, -0.026453, -0.049003, -0.027366, -0.053292, -0.034305, 0.091869),
    3: (-108.11, -0.0091353, 0.00903, -0.0069621, -0.042802, -0.052572, 0.038741, 0.1171),
    4: (-102.69, 0.038892, 0.051407, -0.0040114, -0.033905, -0.013, 0.016774, -0.014199),
    5: (-24.544, -0.041979, -0.094354, -0.020831, -0.030985, -0.0065138, 0.010772, 0.0001712),
    6: (-97.74, -0.012821, 0.057287, -0.0086485, 0.044595, 0.051374, -0.0043445, -0.032418),
    7: (71.613, 0.053333, 0.087871, 0.072954, 0.0025404, 0.0034245, 0.046739, 0.18034),
    8: (35.677, -0.21063, 0.095853, -0.11105, -0.043198, 0.10396, 0.1208, -0.21055),
    9: (25.88, -0.21014, 0.038288, -0.0086168, -0.012185, 0.0098259, 0.031443, -0.020667),
    10: (99.251, -0.034745, -0.060523, 0.01567, -0.0095638, -0.0009569, 0.0054176, -0.0013496),
    11: (-5.3339, -0.011189, 0.020584, -0.01651, 0.0031705, 0.00066411, -0.0005269, 8.2797e-05),
    12: (-4.2273, -0.055389, 0.012238, 0.00061486, -1.3838e-05, 1.1453e-06, -8.1453e-07, -1.8359e-06),
    13: (-104.29, -0.030277, 0.0039167, -0.0017968, -1.2672e-05, -2.5212e-05, 2.0942e-05, -1.943e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3883, 0.08, 1.5441),  # 1
    (INF, 0.4, 1.5441),  # 2: stop
    (-7.5166, 0.03, None),
    (-5.6697, 0.23, 1.5441),
    (9.7457, 0.086, None),  # 5
    (46.658, 0.2, 1.9591),
    (9.4801, 0.342, None),
    (8.9373, 0.243, 1.6713),
    (6.4528, 0.331, None),
    (20.6231, 0.712, 1.5441),  # 10
    (-1.1495, 0.325, None),
    (-0.8366, 0.216, 1.5352),
    (5.4227, 0.121, None),
    (INF, 0.21, 1.5168),
    (INF, 0.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10802252B2/table-1")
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
lens = build(ROWS, angle=39.625)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
