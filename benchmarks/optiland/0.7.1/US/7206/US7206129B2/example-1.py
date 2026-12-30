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
    1: (4.84, 0.73, 5.32),
    2: (0.82, 9.16, 0.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.04, 0.000644, 1.49e-05, -1.49e-06, 3.52e-08),
    3: (-0.5, -0.00117, -3.49e-06, -6.99e-07, 7.93e-08),
    5: (-1.51, -0.00338, -3.86e-05, -0.000151, 4.36e-05),
    6: (1.2, -0.00587, 7.38e-05, -6.03e-05, 1.2e-05),
    7: (-0.34, 0.000507, -7.42e-05, 1.46e-05, -9.79e-08),
    8: (-1.43, 0.00192, 7.01e-05, -7.59e-06, 1.74e-06),
    14: (0.87, 0.000337, 5.82e-06, -7.95e-07, 3.75e-08),
    15: (-8.85, 0.000439, 2.13e-06, -1.67e-07, 1.74e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-28.919, 1.01, 1.52542),  # 1
        (7.431, d2, None),
        (5.033, 2.4, 1.49236),
        (-12.278, d4, None),
        (-5.662, 0.85, 1.49236),  # 5
        (5.222, d6, None),
        (5.507, 2.65, 1.52542),
        (-8.5, 0.5, None),
        (INF, 12.1, 1.52542),
        (INF, 2.18, None),  # 10
        (INF, 0.0, None),
        (14.953, 27.9, 1.52542),
        (INF, 0.95, None),
        (13.87, 1.8, 1.49236),
        (-32.698, 15.5, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7206129B2/example-1")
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
