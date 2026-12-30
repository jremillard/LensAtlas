"""Zoom lens, 6 elements, 35 to 70 mm, f/4.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (10.705, 7.001231),
    2: (5.182, 21.110532),
    3: (1.5, 39.923419),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.0121, 5.9295e-05, 4.8873e-08, 1.709e-09, -1.7692e-11),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (22.126, 3.01, 1.7495),  # 1
        (32.003, 2.0, None),
        (-22.056, 1.61, 1.84666),
        (-67.681, 6.81, None),
        (20.159, 3.01, 1.51602),  # 5
        (-21.428, 1.48, None),
        (INF, d7, None),
        (-128.182, 2.84, 1.51454),
        (-17.609, 0.15, None),
        (-37.495, 1.2, 1.744),  # 10
        (199.858, 5.03, None),
        (-11.474, 1.75, 1.72916),
        (-37.331, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838669A/embodiment-10")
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
