"""Zoom lens, 12 elements, 14 to 42 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d12, d23
    1: (0.6002, 12.7187, 6.4669, 23.29995),
    2: (8.872, 3.467, 7.446, 23.30019),
    3: (14.853, 4.077, 0.856, 23.30025),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.0399e-07, -2.614e-10, -4.9659e-13, 0.0),
    18: (0.0, -1.0649e-05, 4.649e-08, 7.5166e-10, 5e-14),
}  # fmt: skip


def rows(d5, d10, d12, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (85.0712, 1.16, 1.80518),  # 1
        (29.758, 8.0, 1.62374),
        (-163.7286, 0.17, None),
        (26.071, 6.0, 1.49109),
        (191.4729, d5, None),  # 5
        (29.233, 1.04, 1.72916),
        (11.6601, 3.95, None),
        (-20.4964, 1.04, 1.6968),
        (16.423, 3.1, 1.84666),
        (174.3451, d10, None),  # 10
        (-16.6009, 1.0, 1.6968),
        (-25.4742, d12, None),
        (104.7398, 2.6726, 1.762),
        (-45.1397, 0.6433, None),
        (INF, 2.0, None),  # 15
        (19.414, 4.6702, 1.6968),
        (-61.1447, 3.2247, None),
        (-19.2492, 1.4025, 1.84666),
        (19.4429, 5.8839, None),
        (334.8746, 3.9217, 1.56873),  # 20
        (-15.6686, 0.1342, None),
        (29.9458, 3.901, 1.56873),
        (-56.2051, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4749267A/embodiment-2")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
