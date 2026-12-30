"""Zoom viewfinder with a picture inside, 7 elements, 0.394 to 1.049 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (8.2666, 0.8, 5.3399),
    2: (5.9354, 5.622, 2.8492),
    3: (3.4477, 10.2589, 0.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.8801, 8.93195e-05, -1.59803e-05, 2.26734e-07, 0.0),
    3: (-26.0761, 0.000801991, -0.000109865, 4.19307e-06, -1.65929e-07),
    4: (0.7079, 0.00019015, -3.87917e-05, 8.76025e-07, -3.24756e-08),
    5: (-0.4742, 0.000450016, 4.48738e-05, -3.79556e-06, 0.0),
    8: (0.814, -0.0011243, 5.37408e-05, -1.01121e-06, 0.0),
    9: (-2.4434, -0.00105938, 4.60167e-05, -8.38383e-07, 0.0),
    12: (0.0, 0.000497477, -3.14535e-05, -3.04078e-08, 0.0),
    14: (0.0, -0.000827827, 5.41341e-05, -6.06561e-07, 0.0),
    15: (0.0, -4.89807e-06, 7.07749e-06, -9.70475e-08, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-59.3919, 1.0, 1.58423),  # 1
        (10.3748, d2, None),
        (14.1522, 3.7, 1.52542),
        (-9.266, d4, None),
        (-7.5095, 1.0, 1.58425),  # 5
        (13.7636, d6, None),
        (20.387, 10.0, 1.52542),
        (-13.4385, 0.4, None),
        (12.4702, 22.0, 1.52542),
        (INF, 2.0, None),  # 10
        (INF, 7.9991, None),
        (18.8914, 3.1688, 1.52542),
        (-15.1681, 2.0, None),
        (-13.4956, 12.2, 1.52542),
        (-10.7971, 13.5, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6671461B2/example-21")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["objective_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[2])
out["objective_2"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["objective_3"] = focal_length(build(table[0:10], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["fe"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
