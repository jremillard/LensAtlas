"""Camera lens, 8 elements, 11.4 to 26.5 mm, f/2.5 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.57  # no value depends on it

POSITIONS = {  # d6, d15, d19, d21
    1: (8.44, 3.33, 3.03, 0.344873),
    2: (0.8, 2.04, 11.96, 0.331223),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (2.0149, -8.4871e-05, 1.2499e-05, -3.1977e-07, 0.0, 0.0, 0.0),
    4: (-1.0807, -0.00010826, 1.2448e-05, -3.3945e-07, 0.0, 0.0, 0.0),
    10: (0.0, -0.00044337, -1.0161e-05, -2.3551e-07, 0.0, 0.0, 0.0),
    11: (-72.3056, -0.0001463, -5.6593e-06, 0.0, 0.0, 0.0, 0.0),
    14: (-0.9839, 0.0, -1.0066e-05, 6.015e-06, 0.0, 0.0, 0.0),
    15: (1.5561, 0.00061265, -1.5019e-05, 6.8345e-06, 0.0, 0.0, 0.0),
    16: (-15.53, 0.0025008, -8.9173e-05, 2.6688e-06, 1.2304e-06, 0.0, 0.0),
    17: (-11.3717, -0.00037816, -0.00055924, 4.5411e-05, 4.8107e-06, 0.0, 0.0),
    18: (-15.0, -0.022033, 0.0032619, -0.00070389, 0.00013539, -9.543e-06, 0.0),
    19: (3.7659, -0.0035112, -0.00206, 0.0012027, -0.00030344, 4.1487e-05, -2.3612e-06),
}  # fmt: skip


def rows(d6, d15, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 5.0, 1.717),  # 1
        (INF, 1.8, None),
        (-15.632, 0.65, 1.544),
        (12.7, 0.17, None),
        (13.248, 0.87, 1.847),  # 5
        (23.577, d6, None),
        (INF, 0.0, None),
        (7.104, 1.42, 1.497),
        (39.407, 0.1, None),
        (9.641, 2.01, 1.544),  # 10
        (-46.251, 1.62, None),
        (-115.599, 0.7, 1.805),
        (6.678, 0.27, None),
        (7.082, 2.0, 1.535),
        (-12.652, d15, None),  # 15
        (-13.883, 2.0, 1.65038),
        (-5.88, 0.49, None),
        (-4.174, 0.64, 1.535),
        (55.86, d19, None),
        (INF, 0.21, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12674968B2/table-11")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
