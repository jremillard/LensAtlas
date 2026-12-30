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
    1: (8.88, 3.95, 0.6),
    2: (4.01, 4.65, 4.77),
    3: (1.35, 1.97, 10.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00097405, -4.9829e-05, 1.92789e-06, -2.8761e-08),
    3: (0.0, -0.000591214, -2.44674e-05, 5.04648e-06, -2.66289e-07),
    5: (0.0, -0.00321693, 1.06621e-05, -3.53523e-06, -2.40878e-07),
    6: (0.0, -0.00101739, 2.88015e-05, -2.00661e-07, -1.56861e-07),
    11: (0.0, -0.00011936, 1.9029e-06, -6.8942e-08, 6.7482e-10),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-12.444, 1.0, 1.58423),  # 1
        (8.864, d2, None),
        (6.511, 1.8, 1.49241),
        (-55.776, d4, None),
        (-14.544, 2.78, 1.49241),  # 5
        (-5.477, d6, None),
        (INF, 14.5, 1.52542),
        (INF, 1.22, None),
        (9.102, 29.5, 1.52542),
        (INF, 1.55, None),  # 10
        (12.554, 2.1, 1.49241),
        (-61.222, 16.5, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5970266A/embodiment-3")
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
