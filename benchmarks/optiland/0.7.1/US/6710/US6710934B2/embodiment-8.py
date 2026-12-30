"""Zoom lens, 7 elements, 8.21 to 23.63 mm, f/2.82 to 5.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (19.93, 8.754, 2.719, 1.407819),
    2: (7.276, 17.626, 2.045, 1.408102),
    3: (2.497, 26.029, 1.811, 1.408917),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.708475, -3.04314e-06, 4.65971e-07, -2.29706e-08, 2.09566e-10),
    6: (-3.58538, -2.52737e-05, -5.45103e-06, -2.15667e-07, 4.32513e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (250.0, 1.5, 1.8043),  # 1
        (6.948, 2.33, None),
        (12.647, 2.49, 1.847),
        (46.07, d4, None),
        (INF, 0.6, None),  # 5
        (10.21, 3.5, 1.5145),
        (-18.918, 0.29, None),
        (13.73, 2.37, 1.835),
        (-7.102, 0.6, 1.6727),
        (5.521, d10, None),  # 10
        (22.163, 2.55, 1.5168),
        (-40.6, d12, None),
        (INF, 3.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710934B2/embodiment-8")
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
