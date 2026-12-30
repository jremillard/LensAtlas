"""Wide-angle lens, 5 elements, 3.01 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.743089

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.5329, -0.031461, 0.62191, -5.8479, 33.199, -117.23, 259.07, -348.25, 260.08, -83.102),
    3: (-67.8417, 0.19245, -0.38999, -0.64027, 14.954, -93.745, 314.11, -604.14, 623.2, -268.58),
    4: (39.6268, -0.21945, 0.089703, -2.9893, 24.536, -117.03, 324.17, -526.64, 461.63, -171.16),
    5: (79.6637, -0.013835, -1.4291, 7.3427, -23.093, 47.066, -60.288, 46.683, -20.091, 3.7605),
    6: (99.0, 0.12637, -1.7406, 7.4193, -20.513, 37.355, -42.868, 29.704, -11.361, 1.8453),
    7: (0.8019, 0.059016, -0.58087, 0.40162, 0.51855, -1.0927, 0.7135, -0.15879, 0.0, 0.0),
    8: (9.3459, 0.16915, -0.26477, -0.91663, 2.5985, -2.6114, 1.2674, -0.25628, -0.0098423, 0.0084397),
    9: (-3.9959, -0.00012094, 0.18637, -0.92169, 1.5468, -1.242, 0.55358, -0.14195, 0.019783, -0.0011716),
    10: (-0.0698, 0.24561, -0.93615, 1.684, -1.7554, 1.1276, -0.44706, 0.10665, -0.014081, 0.00079432),
    11: (-2.5417, -0.3066, 0.28577, -0.18491, 0.082619, -0.025807, 0.0055585, -0.00078538, 6.5123e-05, -2.3858e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.4056, 0.1827, 1.55),  # 1
    (INF, 0.246, 1.55),  # 2: stop
    (3.5973, 0.3787, None),
    (-5.6493, 0.24, 1.67),
    (28.6692, 0.0663, None),  # 5
    (INF, 0.71, 1.55),
    (-2.378, 0.1906, None),
    (-4.5722, 0.4697, 1.55),
    (-0.9578, 0.3696, None),
    (-1.8136, 0.3398, 1.55),  # 10
    (1.3753, 0.3938, None),
    (INF, 0.11, 1.52),
    (INF, 0.3594, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10921560B2/table-19")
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
lens = build(ROWS, angle=45.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
