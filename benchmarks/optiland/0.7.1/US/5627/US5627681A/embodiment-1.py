"""Projection zoom lens with a Fresnel lens, 104 to 163 mm, f/3.25 to 4.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d18, d20
    1: (29.28898, 1.01671, 62.62536, 10.6959),
    2: (11.92644, 1.71068, 80.01553, 10.31434),
    3: (1.41862, 2.16345, 102.58417, 3.952817),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (-20.839, -5.6649e-06, 3.4747e-09, -1.0216e-12, 1.5897e-16, -1.2098e-20),
}  # fmt: skip


def rows(d6, d12, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-449.52243, 4.0, 1.74106),  # 1
        (64.93259, 7.010745, None),
        (791.82499, 5.822189, 1.742862),
        (209.08832, 2.442789, None),
        (89.63345, 5.64497, 1.718216),  # 5
        (672.85307, d6, None),
        (86.66644, 6.1, 1.71742),
        (-226.71036, 0.296025, None),
        (53.2327, 13.499513, 1.487701),
        (-114.15475, 3.0, 1.740199),  # 10
        (133.34274, 5.607067, None),
        (INF, d12, None),
        (165.47226, 3.725753, 1.722213),
        (70.27022, 22.672875, None),
        (150.32043, 9.804426, 1.515172),  # 15
        (-99.53541, 16.422099, None),
        (-36.56901, 5.760321, 1.744),
        (-57.93851, d18, None),
        (INF, 2.1, 1.492),
        (-53.24746, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5627681A/embodiment-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
