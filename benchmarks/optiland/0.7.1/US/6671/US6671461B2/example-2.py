"""Zoom viewfinder with a picture inside, 7 elements, 0.685 to 2.016 times. Optiland 0.7.1.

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
    1: (11.607, 1.1067, 6.3793),
    2: (8.0586, 7.0086, 4.0397),
    3: (4.1006, 13.2454, 1.6737),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3017, 4.40512e-05, 1.04845e-06, -4.86973e-09),
    3: (-0.1847, -0.000174316, -2.38197e-07, -6.24988e-09),
    6: (-0.0683, -0.000482178, 3.96724e-06, -3.64804e-08),
    8: (0.1808, 9.81681e-05, 8.46115e-07, 8.50642e-09),
    12: (0.0, -0.000568528, -1.76882e-07, 0.0),
    14: (0.0, -5.49243e-05, 1.22082e-06, 0.0),
    15: (0.0, -2.37429e-05, 1.03731e-06, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (37.0457, 1.0, 1.58423),  # 1
        (9.232, d2, None),
        (9.5256, 4.476, 1.49241),
        (-22.0049, d4, None),
        (-10.2911, 0.7, 1.58423),  # 5
        (9.8912, d6, None),
        (36.5176, 3.5263, 1.52542),
        (-11.257, 0.5, None),
        (17.5358, 29.0967, 1.52542),
        (-218.6484, 2.7527, None),  # 10
        (INF, 2.9177, None),
        (19.1732, 17.0445, 1.52542),
        (-20.5269, 1.4765, None),
        (39.9369, 3.4455, 1.52542),
        (-20.1555, 15.7651, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6671461B2/example-2")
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
