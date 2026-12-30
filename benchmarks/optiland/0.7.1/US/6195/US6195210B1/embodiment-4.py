"""Zoom lens, 5 elements, 39.028 to 77.345 mm, f/4.66 to 9.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (9.36, 11.261332),
    2: (4.49, 28.026319),
    3: (1.41, 49.04435),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (27.068, 8.42634e-05, 4.83586e-07, 2.5459e-08, -3.4174e-10),
    7: (29.223, 9.81398e-05, 4.45386e-08, 3.94165e-08, -5.22984e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (35.56, 1.17, 1.49241),  # 1
        (37.87, 1.82, None),
        (INF, 1.31, 1.58144),
        (10.474, 9.31, 1.51823),
        (-11.804, 0.25, None),  # 5
        (INF, d6, None),
        (-48.683, 3.29, 1.52542),
        (-41.739, 6.03, None),
        (-9.645, 2.43, 1.52542),
        (-45.255, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195210B1/embodiment-4")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
