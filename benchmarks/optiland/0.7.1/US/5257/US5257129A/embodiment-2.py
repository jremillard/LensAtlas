"""Zoom viewfinder, angular magnification 0.36 to 0.81. Optiland 0.7.1.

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
    1: (4.833, 10.047, 8.93),
    2: (1.833, 7.203, 14.775),
    3: (1.2, 1.908, 20.703),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.002043, 2.1201e-05, -1.2153e-07),
    3: (0.0, -0.0025267, 7.1625e-07, -1.6661e-08),
    5: (0.0, -0.00018141, 3.2813e-05, -2.744e-06),
    11: (0.0, -3.5281e-05, -8.9458e-08, -1.5212e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-17.7499, 1.0, 1.58362),  # 1
        (8.3198, d2, None),
        (5.6779, 1.5411, 1.4923),
        (15.031, d4, None),
        (15.0642, 1.6516, 1.4923),  # 5
        (-13.6408, d6, None),
        (10.8787, 9.2888, 1.4923),
        (INF, 1.0, None),
        (INF, 31.7178, 1.4923),
        (-17.4854, 1.0, None),  # 10
        (12.1548, 4.9248, 1.4923),
        (18.5321, 15.0, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257129A/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
