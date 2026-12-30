"""Zoom viewfinder that shares its front lenses with an electronic camera, 0.32x to 0.71x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (14.284, 0.3),
    2: (11.65, 1.264),
    3: (10.218, 2.043),
    4: (8.01, 3.684),
    5: (6.563, 5.229),
    6: (5.385, 7.002),
}

ASPHERES = {  # surface: K, A4
    7: (0.0, -0.00185786),
    10: (0.0, -0.00128563),
    13: (0.0, 0.000200858),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (20.4791, 0.75, 1.88815),  # 1
        (6.6466, d2, None),
        (13.2967, 1.833, 1.83945),
        (-19.1063, d4, None),
        (INF, 3.24, None),  # 5
        (INF, 5.942, None),
        (-6.21371, 3.909, 1.5956),
        (-214.2158, 2.958, None),
        (23.5217, 3.714, 1.52692),
        (-14.87332, 0.75, None),  # 10
        (INF, 6.882, None),
        (10.6618, 5.579, 1.52692),
        (-20.69256, 2.004, None),
        (-12.5, 5.772, 1.52692),
        (INF, 7.5, 1.52692),  # 15
        (INF, 8.253, 1.52692),
        (INF, 12.886, 1.52692),
        (-9.3851, 1.031, None),
        (-7.7269, 1.5, 1.5956),
        (40.16704, 0.75, None),  # 20
        (25.43669, 2.666, 1.52692),
        (-14.77141, 13.92, None),
        (INF, 0.0, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6556791B1/table-6")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["gamma_4"] = angular_magnification(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["gamma_5"] = angular_magnification(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["gamma_6"] = angular_magnification(lens)
out["pupil_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
