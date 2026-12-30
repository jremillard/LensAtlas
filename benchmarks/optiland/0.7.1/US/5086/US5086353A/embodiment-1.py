"""Viewfinder, 6 elements, angular magnification 0.508 to 1.52. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6
    1: (26.596, 27.562),
    2: (7.024, 39.572),
    3: (0.5, 51.582),
}

ASPHERES = {  # surface: K
    1: (-5.000107,),
    3: (-4.608165,),
    7: (-2.316301,),
    11: (-1.0075,),
}  # fmt: skip


def rows(d2, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-42.13, 1.148, 1.713),  # 1
        (46.17, d2, None),
        (24.515, 5.0, 1.4914),
        (-13.289, 0.5, None),
        (-9.178, 1.5, 1.584),  # 5
        (-10.782, d6, None),
        (16.809, 3.4, 1.4914),
        (-57.466, 25.5, None),
        (-94.616, 1.3, 1.584),
        (9.209, 0.5, None),  # 10
        (8.0, 3.7, 1.4914),
        (-13.181, 13.0, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5086353A/embodiment-1")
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
