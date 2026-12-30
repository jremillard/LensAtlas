"""Zoom lens, 6 elements, 39 to 82.6 mm, f/4.4 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (11.43, 15.20506),
    2: (3.91, 39.59447),
    3: (0.1, 65.69191),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.154e-06, 8.379e-07, 3.433e-09, 9.794e-12, -3.311e-12, 3.037e-14),
    2: (0.0, 8.732e-05, 1.241e-06, 1.112e-08, -1.748e-10, 1.57e-12, 1.056e-14),
    12: (-1.0, -2.376e-05, 5.626e-08, -3.937e-09, 1.637e-11, 2.414e-13, -1.88e-15),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-50.25, 1.5, 1.5949),  # 1
        (-80.44, 3.33, None),
        (INF, 2.51, None),
        (-81.95, 1.5, 1.5949),
        (24.91, 0.05, None),  # 5
        (22.92, 3.3, 1.4938),
        (-22.68, 0.2, None),
        (-140.58, 3.3, 1.4938),
        (-16.55, d9, None),
        (-67.64, 2.5, 1.5949),  # 10
        (-18.43, 3.2, None),
        (-10.94, 2.0, 1.5387),
        (53.26, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315440A/example-1")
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
out["back_1"] = None  # this program cannot calculate it
out["back_2"] = None  # this program cannot calculate it
out["back_3"] = None  # this program cannot calculate it
print(json.dumps(out))
