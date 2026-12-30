"""Zoom lens, 7 elements, 36 to 67.9 mm, f/4.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (10.778, 6.998493),
    2: (5.548, 20.529896),
    3: (2.003, 37.829533),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 4.0296e-05, 5.3877e-08, 1.0126e-09),
    11: (0.0, -1.3518e-05, 8.8531e-08, -1.8306e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (20.504, 2.0, 1.744),  # 1
        (34.663, 2.5, None),
        (-18.065, 1.8, 1.72825),
        (INF, 1.6, None),
        (6442.816, 3.37, 1.59551),  # 5
        (-37.902, 0.16, None),
        (37.266, 3.5, 1.55963),
        (-20.105, 0.53, None),
        (INF, d9, None),
        (774.053, 4.12, 1.51454),  # 10
        (-16.899, 0.34, None),
        (-23.288, 2.18, 1.72916),
        (128.621, 5.0, None),
        (-11.43, 1.86, 1.72916),
        (-25.669, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838669A/embodiment-14")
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
