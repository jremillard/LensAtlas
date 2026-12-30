"""Viewfinder, angular magnification 0.4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.532, -0.00019713, -2.1883e-06, -7.8732e-08),
    6: (-0.7572, 0.0014551, -3.0682e-05, 1.0655e-06),
    9: (0.0, -0.00019777, 6.2186e-06, -9.4839e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.183, 1.9, 1.49241),  # 1
    (-100.0, 0.2, None),
    (INF, 9.0, 1.49241),
    (INF, 0.2, None),
    (100.0, 3.49, 1.49241),  # 5
    (-3.958, 4.82, None),
    (21.5, 30.0, 1.49241),
    (INF, 0.78, None),
    (16.093, 2.48, 1.49241),
    (-31.759, 15.0, None),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5341186A/finder-1")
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
