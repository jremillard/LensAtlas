"""Zoom lens, 8 elements, 39 to 83 mm, f/3.2 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (14.45, 7.283429),
    2: (3.88, 49.26994),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (0.0, -6.94e-06, 6.13e-08, -1.86e-09, 1.45e-11, 0.0, -3.43e-16),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (20.69, 2.03, 1.68893),  # 1
        (51.09, 1.92, None),
        (-19.23, 5.0, 1.834),
        (20.01, 3.32, 1.51633),
        (-32.02, 0.4, None),  # 5
        (74.04, 2.68, 1.58913),
        (-22.81, 0.15, None),
        (354.08, 2.02, 1.58913),
        (-40.48, d9, None),
        (-37.011, 2.56, 1.68893),  # 10
        (-21.096, 4.42, None),
        (-16.135, 1.3, 1.713),
        (-142.031, 3.21, None),
        (-21.007, 1.3, 1.62299),
        (-39.782, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5113287A/example-4")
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
print(json.dumps(out))
