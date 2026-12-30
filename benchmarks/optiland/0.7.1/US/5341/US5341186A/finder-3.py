"""Zoom viewfinder, angular magnification 0.35 to 0.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (1.315, 9.035),
    2: (3.316, 7.76),
    3: (4.876, 6.199),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 8.8004e-05, -1.1053e-06, 1.0553e-08),
    3: (0.0, 0.0012665, -4.5753e-05, 1.0995e-06),
    5: (0.0, -0.0010343, 3.2423e-05, -1.4015e-06),
    6: (0.0, 0.0011272, -3.7745e-06, 1.4733e-06),
    9: (0.0, -0.00013389, 5.2248e-06, -1.2695e-07),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (11.985, 2.925, 1.49241),  # 1
        (-50.324, d2, None),
        (-9.721, 1.0, 1.58423),
        (7.328, d4, None),
        (5.813, 10.5, 1.49241),  # 5
        (-7.078, 8.268, None),
        (14.144, 30.0, 1.49241),
        (INF, 0.7, None),
        (15.09, 4.0, 1.49241),
        (-34.368, 15.0, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5341186A/finder-3")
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
