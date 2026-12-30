"""Viewfinder, 6 elements, angular magnification 0.3 to 0.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (8.54, 4.13, 0.6),
    2: (3.68, 3.66, 4.9),
    3: (1.26, 1.74, 10.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000672145, 2.3628e-05, -2.32149e-06, 5.83859e-08),
    3: (0.0, -0.000520754, -5.86045e-05, 7.33729e-06, -4.78579e-07),
    5: (0.0, -0.00357807, -3.27918e-05, -1.51508e-05, 1.85175e-06),
    6: (0.0, -0.000945186, 1.64627e-05, -3.33427e-06, 4.42304e-07),
    11: (0.0, -0.00011936, 1.9029e-06, -6.8942e-08, 6.7482e-10),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-10.413, 1.0, 1.58423),  # 1
        (9.679, d2, None),
        (5.499, 1.8, 1.49241),
        (71.492, d4, None),
        (-14.955, 2.89, 1.49241),  # 5
        (-5.285, d6, None),
        (INF, 14.65, 1.52542),
        (INF, 1.0, None),
        (9.102, 29.5, 1.52542),
        (INF, 1.55, None),  # 10
        (12.554, 2.1, 1.49241),
        (-61.222, 16.5, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5970266A/embodiment-1")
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
