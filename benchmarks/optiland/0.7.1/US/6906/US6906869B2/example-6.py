"""Zoom lens, 7 elements, 28.893 to 96.8 mm, f/4.96 to 12.4. Optiland 0.7.1.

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

POSITIONS = {  # d9, d13
    1: (12.14, 7.513189),
    2: (5.5, 30.897119),
    3: (1.92, 73.07238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -8.02446e-05, 8.17849e-08, -3.05497e-09, -8.4569e-10),
    8: (0.0, 1.76606e-06, 1.97215e-07, -2.40647e-08, -3.95332e-10),
    10: (-26.024, 6.31504e-06, 3.72531e-08, 5.03778e-09, 2.01988e-12),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-16.942, 1.5, 1.804),  # 1
        (10.774, 4.01, 1.72342),
        (-16635.07, 0.3, None),
        (13.182, 1.5, 1.72151),
        (8.549, 4.32, 1.48749),  # 5
        (-801.844, 1.68, None),
        (21.885, 3.2, 1.58313),
        (-20.473, 1.0, None),
        (INF, d9, None),
        (-42.0, 2.3, 1.58423),  # 10
        (-24.113, 5.22, None),
        (-10.325, 1.5, 1.713),
        (-116.271, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6906869B2/example-6")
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
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
