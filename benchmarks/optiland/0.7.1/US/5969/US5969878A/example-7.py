"""Zoom lens, 9 elements, 5.2 to 15.2 mm, f/2.8 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d17, d19, d22
    1: (15.98, 0.4, 1.0, 5.569664),
    2: (6.3, 3.63, 1.3, 6.565616),
    3: (1.6, 14.73, 1.03, 5.569388),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (1.04284, 0.000107502, -8.06248e-06, 4.81929e-07, -1.05942e-08),
    8: (-0.57772, -1.17349e-05, -3.33487e-05, 4.24926e-06, -1.88087e-07),
}  # fmt: skip


def rows(d6, d17, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (15.184, 0.8, 1.6968),  # 1
        (6.196, 2.55, None),
        (183.634, 0.8, 1.6968),
        (8.941, 0.99, None),
        (10.907, 1.43, 1.82027),  # 5
        (39.389, d6, None),
        (INF, 0.5, None),
        (10.271, 1.58, 1.58313),
        (-41.589, 0.1, None),
        (5.695, 1.11, 1.7859),  # 10
        (7.037, 1.3, None),
        (23.198, 0.8, 1.84666),
        (5.557, 1.28, None),
        (-21.659, 1.01, 1.48749),
        (-11.793, 0.1, None),  # 15
        (12.022, 1.49, 1.48749),
        (-32.408, d17, None),
        (28.159, 1.19, 1.48749),
        (-33.003, d19, None),
        (INF, 2.0, 1.5168),  # 20
        (INF, 1.1, 1.54072),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969878A/example-7")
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
