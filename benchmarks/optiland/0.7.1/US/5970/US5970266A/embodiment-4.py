"""Viewfinder, 6 elements, angular magnification 0.29 to 0.72. Optiland 0.7.1.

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
    1: (9.06, 3.84, 0.6),
    2: (4.0, 4.75, 4.76),
    3: (1.34, 1.95, 10.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000783504, -7.46906e-06, -4.63678e-07, 1.84215e-08),
    3: (0.0, -0.000795554, -1.25771e-05, 2.56948e-06, -2.91441e-07),
    4: (0.0, -0.000181018, 4.96163e-05, -5.23055e-06, -1.01716e-08),
    5: (0.0, -0.00331806, 4.02877e-06, -1.49531e-05, 4.71839e-07),
    6: (0.0, -0.000899499, 2.34611e-05, -4.98694e-06, 2.44622e-07),
    11: (0.0, -0.00011936, 1.9029e-06, -6.8942e-08, 6.7482e-10),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-11.514, 1.0, 1.58423),  # 1
        (9.303, d2, None),
        (6.103, 1.72, 1.49241),
        (-524.349, d4, None),
        (-13.628, 2.77, 1.49241),  # 5
        (-5.197, d6, None),
        (INF, 14.67, 1.52542),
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
    lens = Optic("US5970266A/embodiment-4")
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
