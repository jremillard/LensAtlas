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
    1: (4.91, 0.69, 5.28),
    2: (0.8, 9.21, 0.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.57, 0.000585, 2.02e-05, -1.82e-06, 4.29e-08),
    3: (-0.49, -0.00113, -1.08e-05, 2.43e-07, 2.81e-08),
    5: (-1.41, -0.00283, -6.75e-05, -0.000138, 3.92e-05),
    6: (1.3, -0.00538, 8.55e-05, -6.37e-05, 1.18e-05),
    7: (-0.39, 0.000438, -4.43e-05, 1.14e-05, -1.38e-07),
    8: (-0.72, 0.00204, 5.24e-05, -1.02e-06, 9.94e-07),
    14: (0.91, 0.000249, 5.7e-06, -1.24e-06, 6.66e-08),
    15: (-8.78, 0.000352, 2.38e-06, -6.58e-07, 5.18e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-27.563, 1.0, 1.52542),  # 1
        (7.681, d2, None),
        (5.128, 2.24, 1.49236),
        (-12.175, d4, None),
        (-5.515, 0.85, 1.49236),  # 5
        (5.407, d6, None),
        (5.504, 2.82, 1.52542),
        (-8.566, 0.5, None),
        (INF, 12.55, 1.56883),
        (INF, 2.18, None),  # 10
        (INF, 0.0, None),
        (15.034, 27.9, 1.52542),
        (INF, 0.95, None),
        (13.678, 1.8, 1.49236),
        (-33.937, 15.5, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7206129B2/example-3")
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
