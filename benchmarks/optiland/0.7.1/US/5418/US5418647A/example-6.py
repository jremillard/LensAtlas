"""Zoom lens, 6 elements, 36.03 to 68.45 mm, f/3.9 to 7.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (11.94, 10.05514),
    2: (7.73, 22.49748),
    3: (4.7, 39.50869),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.62371, -0.0001158, -8.6652e-07, 0.0),
    3: (1.101, 7.587e-05, 8.438e-07, 0.0),
    8: (0.0, 7.3028e-05, 7.0097e-08, 6.5497e-09),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (38.14, 1.5, 1.583),  # 1
        (30.109, 2.0, None),
        (-12.451, 1.5, 1.583),
        (-13.136, 3.0, None),
        (42.264, 0.8, 1.62004),  # 5
        (16.188, 3.0, 1.48749),
        (-13.42, d7, None),
        (-40.381, 2.86, 1.583),
        (-22.74, 4.46, None),
        (-9.897, 1.2, 1.713),  # 10
        (-53.394, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5418647A/example-6")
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
