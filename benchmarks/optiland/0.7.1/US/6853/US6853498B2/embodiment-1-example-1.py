"""Zoom lens for a digital camera, 4.85-14.56 mm, embodiment 1, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (17.0, 4.2, 2.59, 0.8),
    2: (6.2, 9.21, 2.1, 0.8),
    3: (2.5, 13.82, 1.9, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (9.929459, -4.76551e-05, -1.71517e-05, 1.52764e-06, -5.03541e-08),
    4: (0.0, -0.000302111, -1.60862e-05, 1.35042e-06, -4.78513e-08),
    8: (1.034274, -0.000377288, 1.30637e-05, -6.1098e-08, -1.86447e-07),
    9: (26.83951, 0.00113742, 7.11799e-07, 1.85091e-05, -4.17753e-06),
    10: (-0.362413, -0.000142794, 1.95844e-05, 3.84404e-05, -1.94193e-06),
    11: (-4.8569, -0.00444994, 0.000358815, -2.46853e-06, 1.67076e-07),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-38.789, 0.8, 1.63135),  # 1
        (5.449, 1.56, None),
        (16.102, 1.82, 1.684),
        (INF, d4, None),
        (INF, 0.8, None),  # 5
        (4.69, 3.3, 1.61369),
        (-7.711, 0.1, None),
        (-8.291, 1.25, 1.684),
        (13.609, d9, None),
        (-5.897, 1.43, 1.58303),  # 10
        (-4.579, d11, None),
        (INF, 1.13, 1.5168),
        (INF, 1.0, None),
        (INF, 0.5, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853498B2/embodiment-1-example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
