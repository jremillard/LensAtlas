"""Zoom viewfinder, angular magnification 0.41 to 0.77. Optiland 0.7.1.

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
    1: (9.116, 5.667, 5.094),
    2: (5.29, 2.175, 12.413),
    3: (1.0, 1.0, 17.868),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.0788e-05, -4.0427e-05, 6.2311e-06),
    4: (0.0, 0.00065521, 5.8398e-06, 1.053e-07),
    6: (0.0, 8.6696e-06, -1.9119e-07, 3.5113e-07),
    12: (0.0, 4.3888e-05, -1.5059e-06, 3.3661e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-16.4443, 1.0, 1.58362),  # 1
        (128.2557, d2, None),
        (7.656, 5.223, 1.4926),
        (-13.7998, d4, None),
        (-36.5906, 1.0, 1.58362),  # 5
        (71.2092, d6, None),
        (13.6359, 2.9, 1.4926),
        (INF, 1.0, None),
        (30.7824, 39.9, 1.4926),
        (INF, 0.82, None),  # 10
        (20.352, 2.5, 1.4926),
        (-43.4091, 13.5, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5173806A/embodiment-1")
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
