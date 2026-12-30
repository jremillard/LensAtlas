"""Zoom lens, 9 elements, 36 to 67.9 mm, f/3.6 to 6.3. Optiland 0.7.1.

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

POSITIONS = {  # d4, d13, d19
    1: (7.4, 8.44, 10.43117),
    2: (3.0, 6.27, 19.3239),
    3: (2.43, 1.87, 37.32788),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, 4.062e-05, -1.011e-05, -1.887e-05, 3.103e-07, -1.151e-07, -3.411e-09, 4.735e-10, 2.694e-11, -5.007e-12),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-48.92, 1.2, 1.72),  # 1
        (33.35, 0.13, None),
        (17.6, 2.95, 1.68893),
        (27.81, d4, None),
        (21.83, 3.42, 1.57135),  # 5
        (-40.38, 0.18, None),
        (12.73, 2.92, 1.57135),
        (33.66, 0.77, None),
        (-42.35, 1.98, 1.84666),
        (13.66, 0.73, None),  # 10
        (21.97, 2.29, 1.68893),
        (-23.54, 1.2, None),
        (INF, d13, None),
        (-33.98, 3.16, 1.68893),
        (-12.34, 1.26, None),  # 15
        (-11.68, 1.0, 1.7725),
        (-39.09, 2.4, None),
        (-13.02, 1.27, 1.7725),
        (-22.84, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270866A/example-12")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
