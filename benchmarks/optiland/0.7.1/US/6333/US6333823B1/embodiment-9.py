"""Zoom lens for a digital camera, 10 elements, 7.5 to 21.2 mm, f/2.8 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.38  # no value depends on it

POSITIONS = {  # d2, d8, d11, d18, d22
    1: (2.0, 11.263, 11.274, 5.962, 0.0036),
    2: (11.956, 1.307, 2.774, 14.462, 0.0085),
    3: (11.763, 1.5, 0.992, 16.244, 0.0101),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -0.00072, -1.017e-05, -2.324e-07),
}  # fmt: skip


def rows(d2, d8, d11, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (33.363, 4.319, 1.48749),  # 1
        (617.255, d2, None),
        (27.003, 1.4, 1.834),
        (7.588, 4.178, None),
        (-35.577, 1.3, 1.804),  # 5
        (22.093, 1.02, None),
        (15.786, 3.2, 1.80518),
        (-661.726, d8, None),
        (INF, 10.0, 1.51633),
        (INF, 1.0, None),  # 10
        (INF, d11, None),
        (8.546, 2.822, 1.497),
        (-291.107, 0.1, None),
        (9.64, 2.45, 1.48749),
        (101.558, 1.2, 1.84666),  # 15
        (16.271, 1.422, None),
        (21.061, 1.3, 1.6691),
        (10.656, d18, None),
        (-32.322, 2.0, 1.6727),
        (-16.899, 4.999, None),  # 20
        (INF, 3.79, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333823B1/embodiment-9")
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
