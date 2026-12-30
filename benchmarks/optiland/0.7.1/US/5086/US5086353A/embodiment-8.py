"""Viewfinder, 7 elements, angular magnification 0.468 to 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (25.556, 30.47),
    2: (6.77, 42.95),
    3: (0.5, 55.42),
}

ASPHERES = {  # surface: K
    2: (4.283682,),
    4: (0.749085,),
    6: (-0.287044,),
    9: (-1.6,),
    13: (-1.3,),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (38.783, 1.2, 1.584),  # 1
        (24.348, 2.0, None),
        (107.21, 1.2, 1.584),
        (17.939, d4, None),
        (-27.556, 4.0, 1.4914),  # 5
        (-24.709, 1.0, None),
        (98.816, 2.5, 1.4914),
        (-13.343, d8, None),
        (14.3, 3.4, 1.4914),
        (-75.0, 25.5, None),  # 10
        (-94.616, 1.3, 1.584),
        (9.209, 0.5, None),
        (8.0, 3.7, 1.4914),
        (-13.181, 13.0, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5086353A/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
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
