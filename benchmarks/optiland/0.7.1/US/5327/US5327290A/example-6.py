"""Zoom lens, 4 elements, 29 to 67.5 mm, f/3.6 to 8.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (14.394, 5.794262),
    2: (8.151, 21.283929),
    3: (4.04, 45.020773),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.11953, -9.1081e-05, 6.3195e-07, -8.6078e-09),
    2: (-0.11075, 4.7953e-05, 1.8789e-06, -1.1747e-09),
    4: (-0.05303, 2.1869e-05, 8.0788e-09, 7.4423e-10),
    5: (-0.07142, 1.6011e-05, -1.7117e-07, 2.5878e-11),
    7: (-0.46873, -3.9602e-05, -5.791e-07, 1.7833e-09),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-57.697, 4.35, 1.683),  # 1
        (50.091, 4.11, None),
        (26.165, 3.5, 1.51728),
        (-12.491, d4, None),
        (-18.38, 3.0, 1.683),  # 5
        (-14.084, 5.226, None),
        (-10.28, 1.044, 1.781),
        (-45.743, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-6")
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
