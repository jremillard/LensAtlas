"""Zoom lens, 8 elements, 28.8 to 68.5 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d17
    1: (41.5241, -0.4403, 40.5564),
    2: (12.6069, 3.9997, 52.4443),
    3: (1.9974, 5.9997, 64.6927),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.008e-06, 5.53e-09, 1.571e-11, 5.697e-14),
}  # fmt: skip


def rows(d6, d16, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (170.505, 1.8, 1.77279),  # 1
        (22.464, 5.8, None),
        (66.081, 2.0, 1.50137),
        (28.454, 4.1, None),
        (34.055, 5.4, 1.68893),  # 5
        (175.461, d6, None),
        (INF, 0.5, None),
        (38.533, 4.0, 1.48749),
        (-90.438, 0.1, None),
        (29.295, 3.1, 1.48749),  # 10
        (67.165, 0.1, None),
        (20.749, 5.5, 1.4645),
        (-79.477, 7.05, 1.80384),
        (16.202, 2.5, None),
        (392.241, 3.0, 1.57501),  # 15
        (-35.608, d16, None),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5076677A/embodiment-1")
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
