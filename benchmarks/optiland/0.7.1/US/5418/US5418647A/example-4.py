"""Zoom lens, 5 elements, 39.03 to 59.09 mm, f/5.4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (10.14, 18.217416),
    2: (7.11, 28.709092),
    3: (4.68, 41.431929),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (3.0871, -0.00016594, -4.0124e-07, 0.0),
    4: (0.0, 2.1702e-05, 2.111e-06, 0.0),
    8: (0.0, -3.2581e-05, -9.4637e-08, -6.7484e-09),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (37.025, 1.5, 1.583),  # 1
        (17.144, 2.0, None),
        (-15.926, 1.5, 1.583),
        (-18.135, 3.0, None),
        (36.605, 3.0, 1.48749),  # 5
        (-11.519, d6, None),
        (-25.392, 2.8, 1.492),
        (-12.584, 3.15, None),
        (-9.518, 1.2, 1.65844),
        (-73.752, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5418647A/example-4")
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
