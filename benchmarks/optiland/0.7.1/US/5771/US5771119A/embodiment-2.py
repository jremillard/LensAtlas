"""Zoom viewfinder, angular magnification 0.32 to 0.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (1.8, 18.417, 4.75),
    2: (6.524, 11.299, 7.149),
    3: (5.724, 4.087, 15.221),
}

ASPHERES = {  # surface: K, A4, A6
    2: (1.18718634036, 0.0001771692856939, 0.0),
    4: (-5.376611095, 0.0, 0.0),
    5: (-8.348755689, 0.0001214176906207, -2.638566830767e-06),
    12: (-11.19761956, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 2.5, 1.49176),  # 1
        (-16.129, d2, None),
        (-12.285, 1.0, 1.49176),
        (8.714, d4, None),
        (12.439, 3.03, 1.49176),  # 5
        (-11.753, d6, None),
        (INF, 11.0, None),
        (11.1, 4.5, 1.49176),
        (INF, 4.8, None),
        (INF, 25.4, 1.49176),  # 10
        (INF, 2.55, None),
        (26.842, 3.0, 1.49176),
        (-22.671, 17.0, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5771119A/embodiment-2")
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
