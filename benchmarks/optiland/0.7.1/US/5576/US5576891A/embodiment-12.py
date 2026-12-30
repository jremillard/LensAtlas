"""Zoom lens, 7 elements, 39.164 to 101.891 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (16.37, 7.370842),
    2: (7.81, 31.969006),
    3: (2.5, 71.972873),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.25251, 7.80871e-06, -7.93646e-08, 2.08897e-09, 2.16979e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (16.174, 2.1, 1.56732),  # 1
        (32.444, 1.57, None),
        (-16.985, 1.5, 1.835),
        (16.136, 4.99, 1.58913),
        (-19.904, 0.41, None),  # 5
        (58.554, 3.47, 1.58313),
        (-19.144, 0.5, None),
        (INF, d8, None),
        (-54.647, 2.87, 1.70154),
        (-20.356, 2.52, None),  # 10
        (-18.634, 1.5, 1.7433),
        (-465.225, 3.59, None),
        (-16.855, 1.8, 1.5168),
        (-44.083, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-12")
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
