"""Zoom lens, 7 elements, 5.893 to 17 mm, f/2.85 to 5.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (13.113, 5.018, 1.358, 0.9994043),
    2: (4.855, 11.307, 0.958, 0.9976623),
    3: (1.483, 17.0, 1.358, 0.9959867),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6708342, 5.744836e-05, -1.527527e-06, 1.266336e-07, -3.326889e-09),
    6: (-1.8754729, -4.108016e-05, -8.628161e-06, 1.449087e-06, -1.167419e-07),
    12: (-4.8631148, -4.226433e-06, -3.977215e-06, -1.203615e-07, 8.33649e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (162.368, 1.4, 1.80432),  # 1
        (5.683, 2.3, None),
        (10.056, 2.0, 1.84666),
        (25.123, d4, None),
        (INF, 0.6, None),  # 5
        (8.809, 1.8, 1.5145),
        (-17.74, 0.25, None),
        (5.968, 2.5, 1.7859),
        (-11.149, 0.8, 1.72825),
        (3.348, d10, None),  # 10
        (17.042, 2.5, 1.58323),
        (-15.002, d12, None),
        (INF, 1.7, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6757111B2/embodiment-3")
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
