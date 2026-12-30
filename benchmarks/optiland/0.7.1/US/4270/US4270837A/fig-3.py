"""Periscope viewfinder, 8 elements, life size. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4
    1: (0.0, -6.102374e-05),
    2: (0.0, 6.102374e-05),
    3: (0.0, -6.102374e-05),
    4: (0.0, 6.102374e-05),
    13: (0.0, -2.471462e-05),
    14: (0.0, 2.471462e-05),
    15: (0.0, -2.471462e-05),
    16: (0.0, 2.471462e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.46098, 3.048, 1.4917),  # 1
    (-15.46098, 30.8102, None),
    (15.46098, 3.048, 1.4917),
    (-15.46098, 0.0508, None),
    (-15.46098, 0.762, 1.5168),  # 5
    (70.02272, 46.12894, None),
    (-52.64912, 2.54, 1.5168),
    (-34.30778, 0.254, None),
    (31.16326, 2.54, 1.5168),
    (-320.49212, 63.26886, None),  # 10
    (-22.02434, 0.762, 1.5168),
    (67.183, 0.0508, None),
    (20.4978, 3.048, 1.4917),
    (-20.4978, 39.00424, None),
    (20.4978, 3.048, 1.4917),  # 15
    (-20.4978, 15.24, None),
    (INF, -385.4023, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4270837A/fig-3")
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
lens = build(ROWS)
out["gamma"] = angular_magnification(lens)
print(json.dumps(out))
