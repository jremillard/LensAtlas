"""Zoom viewfinder with a picture inside, 7 elements, 0.873 to 2.418 times. Optiland 0.7.1.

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
    1: (29.0804, 1.0, 3.1755),
    2: (15.759, 8.0891, 8.1368),
    3: (8.2552, 22.1773, 2.011),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3021, -3.80325e-05, 5.97449e-07, -2.67271e-09),
    3: (-0.1774, -7.61365e-05, 1.22273e-07, -3.41547e-10),
    6: (-0.0759, -3.60399e-05, -1.18573e-07, 9.28811e-10),
    8: (0.19, 1.33964e-05, 5.39206e-08, -9.03386e-11),
    12: (0.0, -0.00026923, -2.03083e-06, 0.0),
    14: (0.0, 8.14903e-05, -1.34641e-06, 0.0),
    15: (0.0, 0.000181061, -6.24901e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-39.3543, 2.0, 1.58423),  # 1
        (20.1886, d2, None),
        (17.8228, 4.555, 1.49241),
        (-20.6969, d4, None),
        (-26.5948, 0.9712, 1.58423),  # 5
        (21.3842, d6, None),
        (49.7469, 16.0933, 1.52542),
        (-23.8038, 0.6446, None),
        (38.3198, 43.7612, 1.52542),
        (-63.9202, 2.7501, None),  # 10
        (INF, 7.1509, None),
        (-7.981, 3.6432, 1.58423),
        (-11.3215, 1.2765, None),
        (16.6904, 7.6344, 1.52542),
        (-13.221, 15.7651, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6671461B2/example-5")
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
