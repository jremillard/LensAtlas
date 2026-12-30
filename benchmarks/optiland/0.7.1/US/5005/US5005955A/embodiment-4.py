"""Viewfinder, 5 elements, 9 to 16.2 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d8
    1: (7.0753, 0.4408),
    2: (1.1046, 6.3958),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3, -0.0003526, 1.783e-05, -7.944e-06, 2.283e-07),
    8: (-0.45, 0.00177, 6.161e-05, -7.563e-07, 6.326e-07),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-37.237, 1.0, 1.49108),  # 1
        (3.912, 1.3, None),
        (5.985, 1.8, 1.49108),
        (16.103, d4, None),
        (5.165, 2.6, 1.49108),  # 5
        (-72.796, 1.2, None),
        (-12.279, 1.8, 1.49108),
        (-11.056, d8, None),
        (INF, 18.7, 1.49108),
        (-10.5, 0.7, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005955A/embodiment-4")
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
