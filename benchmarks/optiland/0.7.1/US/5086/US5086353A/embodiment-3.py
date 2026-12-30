"""Viewfinder, 5 elements, angular magnification 0.511 to 1.52. Optiland 0.7.1.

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
    1: (19.0, 26.277),
    2: (5.7, 36.09),
    3: (1.2, 46.0),
}

ASPHERES = {  # surface: K
    1: (-9.0,),
    3: (-5.6,),
    5: (-2.2,),
    9: (-0.99,),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-21.0, 1.0, 1.584),  # 1
        (37.4935, d2, None),
        (14.0, 2.5, 1.4914),
        (-17.63, d4, None),
        (14.0, 3.5, 1.4914),  # 5
        (-100.0, 20.07, None),
        (-100.0, 1.3, 1.584),
        (9.3, 0.5, None),
        (8.0, 3.6, 1.4914),
        (-13.17, 13.0, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5086353A/embodiment-3")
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
