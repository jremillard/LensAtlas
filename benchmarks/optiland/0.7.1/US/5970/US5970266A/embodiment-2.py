"""Viewfinder, 6 elements, angular magnification 0.29 to 0.7. Optiland 0.7.1.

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
    1: (8.8, 3.72, 0.59),
    2: (3.66, 4.46, 5.0),
    3: (1.25, 1.69, 10.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00123606, -9.14606e-05, 4.37143e-06, -8.2012e-08),
    3: (0.0, -0.000623293, -3.99039e-06, 6.61955e-06, -5.02208e-07),
    5: (0.0, -0.00325812, -7.10093e-06, -8.58985e-06, 1.38858e-07),
    6: (0.0, -0.000456725, 1.9219e-05, 5.98359e-07, -7.09479e-08),
    11: (0.0, -0.00011936, 1.9029e-06, -6.8942e-08, 6.7482e-10),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-12.319, 1.0, 1.58423),  # 1
        (8.54, d2, None),
        (7.603, 1.68, 1.49241),
        (-16.767, d4, None),
        (-8.484, 3.21, 1.49241),  # 5
        (-4.758, d6, None),
        (INF, 14.35, 1.52542),
        (INF, 1.2, None),
        (9.102, 29.5, 1.52542),
        (INF, 1.55, None),  # 10
        (12.554, 2.1, 1.49241),
        (-61.222, 16.5, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5970266A/embodiment-2")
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
