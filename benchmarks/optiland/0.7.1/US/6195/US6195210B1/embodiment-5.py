"""Zoom lens, 5 elements, 38.283 to 77.789 mm, f/4.66 to 9.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (12.81, 7.544901),
    2: (5.13, 26.567872),
    3: (1.04, 47.154743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (31.513, 7.65671e-05, 1.02719e-07, 1.93022e-08, -1.25252e-10),
    7: (-188.751, 1.96376e-05, -1.05546e-07, 6.22736e-09, -5.17359e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (41.174, 1.12, 1.49241),  # 1
        (48.767, 1.36, None),
        (-113.092, 1.18, 1.56732),
        (9.101, 12.02, 1.51823),
        (-13.049, 0.9, None),  # 5
        (INF, d6, None),
        (-150.666, 2.52, 1.52542),
        (-119.883, 9.52, None),
        (-13.098, 1.44, 1.52542),
        (-98.041, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195210B1/embodiment-5")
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
