"""Zoom lens, 7 elements, 28.379 to 54.868 mm, f/4.1 to 7.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (13.2148, 6.713098),
    2: (7.2156, 20.618297),
    3: (3.3907, 37.759146),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.345, -8.849e-05, -8.754e-07, -5.813e-09, -1.178e-10),
    11: (0.967, 3.937e-05, 1.769e-07, -5.888e-10, 2.974e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-43.6157, 1.2558, 1.65844),  # 1
        (19.3378, 0.6279, None),
        (20.0046, 3.7674, 1.73077),
        (22.2298, 0.3139, None),
        (29.6533, 4.6465, 1.72342),  # 5
        (15.9814, 3.2651, 1.48749),
        (-34.9077, 0.1256, None),
        (35.1275, 2.6372, 1.48749),
        (-12.4333, 1.5069, None),
        (INF, d10, None),  # 10
        (-31.9573, 3.3907, 1.7424),
        (-21.7329, 4.8348, None),
        (-10.4768, 1.2558, 1.62041),
        (-85.4225, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-10")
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
