"""Zoom lens, 7 elements, 38.7 to 102.9 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (14.73, 7.572016),
    2: (7.98, 29.54347),
    3: (3.8, 65.74668),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.763827, 9.74224e-06, 2.78555e-08, 3.93125e-10, 1.52109e-11),
    10: (0.226492, -7.96697e-06, 1.71023e-07, -4.0419e-09, 2.47754e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (20.424, 2.43, 1.54814),  # 1
        (81.604, 1.46, None),
        (-18.83, 1.5, 1.883),
        (60.555, 1.69, None),
        (44.345, 4.95, 1.49831),  # 5
        (-23.875, 0.32, None),
        (43.193, 3.15, 1.497),
        (-19.959, d8, None),
        (-74.313, 3.07, 1.54072),
        (-17.417, 2.1, None),  # 10
        (-16.769, 1.5, 1.755),
        (-424.651, 4.04, None),
        (-12.849, 1.5, 1.497),
        (-31.168, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398135A/embodiment-9")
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
