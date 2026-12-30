"""Zoom projection lens, 13 elements, 15.92 to 30.85 mm, f/2.29 to 3.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d22, d26
    1: (1.03, 26.2, 34.0, 0.4946899),
    2: (5.08, 9.47, 46.68, 0.495999),
    3: (1.05, 1.07, 59.12, 0.475743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-26.8838, 4.2115e-05, -8.26982e-08, 3.19858e-10, -3.19278e-13, 1.29491e-17),
    17: (-54.4543, 1.68637e-05, 2.92463e-08, 3.29212e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (171.137, 2.5, 1.48749),  # 1
        (-303.824, d2, None),
        (71.367, 2.0, 1.81474),
        (13.263, 5.36, None),
        (-45.719, 2.28, 1.6968),  # 5
        (28.898, 4.5, 1.69895),
        (-40.744, 3.74, None),
        (-14.108, 3.75, 1.8061),
        (-30.381, 0.33, None),
        (959.421, 3.2, 1.8061),  # 10
        (-48.769, d11, None),
        (30.546, 4.6, 1.497),
        (-239.684, 0.2, None),
        (81.6, 2.77, 1.5168),
        (-405.896, 11.64, None),  # 15
        (-28.442, 2.86, 1.81474),
        (-107.758, 2.07, None),
        (44.66, 7.13, 1.497),
        (-23.616, 0.2, None),
        (124.975, 1.2, 1.8042),  # 20
        (18.594, 7.72, 1.48749),
        (-60.456, d22, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (INF, 3.0, 1.48745),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7394599B2/table-12")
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
