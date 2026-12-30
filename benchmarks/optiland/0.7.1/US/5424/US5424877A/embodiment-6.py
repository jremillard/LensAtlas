"""Endoscope objective, 6 elements, 1 mm, f/7.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.16721, -0.11591, 0.0),
    11: (-1.3708, 0.0047311, -0.0016145, -0.00027338),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3209, 1.7682),  # 1
    (1.3846, 0.5006, None),
    (2.3736, 0.2567, 1.78472),
    (0.865, 0.3969, None),
    (INF, 1.9447, 1.7725),  # 5
    (INF, 4.3411, 1.7725),
    (-3.4553, 0.9922, None),
    (5.0053, 2.0117, 1.51633),
    (-4.7892, 1.1192, 1.80518),
    (INF, 1.5694, 1.56384),  # 10
    (-4.7932, 4.5886, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-6")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
