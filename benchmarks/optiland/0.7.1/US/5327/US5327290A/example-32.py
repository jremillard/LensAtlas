"""Zoom lens, 4 elements, 29 to 53.3 mm, f/4.1 to 7.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8
    1: (13.305, 6.186235),
    2: (8.179, 17.506245),
    3: (4.399, 32.862393),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (1.168, 0.00015318, 1.2171e-06, -1.3072e-08),
    2: (0.1369, 0.00026026, 2.6458e-06, 7.343e-09),
    5: (-0.3769, 4.5079e-05, 1.7834e-07, 2.6092e-09),
    6: (0.0, 4.1364e-06, 1.4385e-08, 2.356e-10),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-17.75, 3.2, 1.5834),  # 1
        (-46.965, 1.5, None),
        (42.359, 8.609, 1.51728),
        (-11.648, d4, None),
        (-24.045, 3.0, 1.5834),  # 5
        (-17.77, 5.5, None),
        (-10.781, 1.044, 1.8075),
        (-34.64, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-32")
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
