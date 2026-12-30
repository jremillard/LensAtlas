"""Compact zoom lens for 35 mm film, f = 26.05 to 49.61 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5
    1: (6.51,),
    2: (9.37,),
    3: (12.49,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000654, -8.78e-05, 4.47e-05, -8.43e-06, 5.74e-07, 0.0),
    5: (-0.989, -0.000104, -6.91e-05, 1.16e-05, -1.05e-06, 4.68e-08, -8.06e-10),
    6: (-0.705, -2.97e-05, -3.43e-06, 1.25e-07, -3.07e-09, 3.98e-11, -2.22e-13),
}  # fmt: skip


def rows(d5):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (-173.69, 1.4, 1.59452),  # 1
        (23.2558139535, 1.3, None),
        (INF, 2.12, None),
        (60.11, 3.6, 1.49403),
        (-7.1428571429, d5, None),  # 5
        (-10.6382978723, 2.0, 1.53812),
        (1334.15, 35.53371, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5270861A/example-1")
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
lens = build(table)
out["f_1"] = focal_length(lens)
out["front_f"] = focal_length(build(table[0:5], first=1))
out["rear_f"] = focal_length(build(table[5:7], first=6))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["front_bf"] = None  # this program cannot calculate it
print(json.dumps(out))
