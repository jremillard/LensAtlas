"""Zoom viewfinder with a picture inside, 8 elements, 0.685 to 2.016 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (25.8073, 0.9957, 3.5101),
    2: (13.2103, 9.3832, 4.5817),
    3: (8.2556, 20.5408, 1.644),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3018, -0.000108269, 9.30175e-07, -1.42679e-09),
    3: (-0.1791, -0.000131719, 1.67274e-07, -6.28754e-10),
    6: (-0.0761, -0.000110385, -3.75495e-07, 2.90075e-09),
    8: (0.1945, 3.40022e-05, -8.32444e-08, 2.90545e-09),
    12: (0.0, -0.000280853, -6.97108e-06, 0.0),
    16: (0.0, 3.07353e-05, 9.18614e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-31.2936, 1.3442, 1.58423),  # 1
        (16.8814, d2, None),
        (14.1167, 4.152, 1.49241),
        (-20.484, d4, None),
        (-20.2406, 0.9963, 1.58423),  # 5
        (14.9676, d6, None),
        (41.4899, 14.6927, 1.52542),
        (-17.9428, 0.5, None),
        (34.5533, 39.7402, 1.52542),
        (-28.4392, 4.551, None),  # 10
        (INF, 7.9719, None),
        (-9.6322, 3.1829, 1.58423),
        (-10.6815, 1.6105, None),
        (19.4893, 1.0, 1.58423),
        (13.649, 5.4672, 1.49241),  # 15
        (-12.4053, 15.7651, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6671461B2/example-11")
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
