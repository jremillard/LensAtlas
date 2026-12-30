"""Zoom viewfinder, 6 elements. Optiland 0.7.1.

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
    1: (4.83, 0.63, 5.43),
    2: (0.8, 9.21, 0.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.12, 0.000685, 1.17e-05, -1.46e-06, 3.71e-08),
    3: (-0.51, -0.00115, -1.05e-05, 7.53e-07, 6.54e-10),
    5: (-1.37, -0.00453, -9.9e-05, -9.25e-05, 3.58e-05),
    6: (1.19, -0.00835, 0.000159, -6.44e-05, 1.13e-05),
    7: (-0.36, 0.000542, -4.32e-05, 1.43e-05, -1.34e-07),
    8: (-1.5, 0.00205, 6.69e-05, -1.29e-06, 1.58e-06),
    14: (1.0, 0.000294, 7.14e-06, -8.48e-07, 5.56e-08),
    15: (-9.1, 0.0004, 1.28e-06, -1.45e-07, 3.93e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-27.225, 1.01, 1.52542),  # 1
        (7.459, d2, None),
        (5.114, 2.4, 1.49236),
        (-11.782, d4, None),
        (-6.753, 0.85, 1.49236),  # 5
        (4.693, d6, None),
        (5.383, 2.65, 1.52542),
        (-9.102, 0.5, None),
        (INF, 12.1, 1.52542),
        (INF, 2.18, None),  # 10
        (INF, 0.0, None),
        (14.533, 27.9, 1.52542),
        (INF, 0.95, None),
        (14.717, 1.8, 1.49236),
        (-28.483, 15.5, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7206129B2/example-2")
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
out["f_objective_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[2])
out["f_objective_2"] = focal_length(build(table[0:10], first=1))
out["magnification_1"] = None  # this program cannot calculate it
out["magnification_2"] = None  # this program cannot calculate it
print(json.dumps(out))
