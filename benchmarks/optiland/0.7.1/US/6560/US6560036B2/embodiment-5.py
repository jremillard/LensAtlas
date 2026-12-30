"""Zoom viewfinder, angular magnification 0.38 to 1.81. Optiland 0.7.1.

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
    1: (0.15, 2.3818, 10.9983),
    2: (4.3564, 1.5422, 7.6315),
    3: (6.2304, 7.1497, 0.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-5.3164, 9.0709e-05, 1.1923e-06, -9.6583e-08, 1.654e-09),
    4: (-1.5733, -0.00064161, -0.00011889, 1.6807e-05, -7.9022e-07),
    5: (0.2689, 0.000634, -0.00036063, 5.9007e-05, -2.9721e-06),
    7: (-0.3158, 7.9692e-05, 2.9273e-05, 7.935e-08, -3.3333e-09),
    8: (-1.0279, 0.00083306, 2.9815e-05, 0.0, 0.0),
    14: (1.5557, -0.0001908, 9.3853e-06, -5.3593e-07, 8.4903e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (16.2219, 2.0494, 1.52542),  # 1
        (-16.3577, d2, None),
        (-27.5035, 0.8, 1.58423),
        (8.8491, d4, None),
        (-6.1117, 0.8, 1.49235),  # 5
        (169.3019, d6, None),
        (7.6182, 3.0, 1.52542),
        (-13.7657, 0.3, None),
        (INF, 19.8375, 1.52542),
        (INF, 3.0655, None),  # 10
        (INF, 0.0, None),
        (15.2764, 29.35, 1.52542),
        (INF, 1.2, None),
        (15.2205, 2.1, 1.49235),
        (-32.0, 16.5, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6560036B2/embodiment-5")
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
out["fe"] = focal_length(build(table[8:15], first=9))
out["f1"] = focal_length(build(table[0:2], first=1))
out["f2"] = focal_length(build(table[2:4], first=3))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
