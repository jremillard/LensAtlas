"""Zoom lens, 8 elements, 24.7 to 48.5 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d15, d16
    1: (21.5007, 0.0, 38.2274),
    2: (9.2658, 5.8608, 42.319),
    3: (1.099, 9.8608, 51.3635),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.1243e-06, 8.1922e-09, 2.4302e-11, 6.2192e-14),
}  # fmt: skip


def rows(d6, d15, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (64.926, 1.8, 1.64),  # 1
        (19.426, 4.35, None),
        (40.099, 2.0, 1.713),
        (19.352, 11.0, None),
        (27.036, 2.65, 1.80458),  # 5
        (37.267, d6, None),
        (31.83, 3.0, 1.66755),
        (-205.378, 4.4, None),
        (18.742, 5.0, 1.6228),
        (-320.505, 0.5, None),  # 10
        (-67.481, 4.5, 1.86074),
        (17.623, 1.0, None),
        (37.964, 1.1, 1.84042),
        (15.381, 4.8, 1.59507),
        (-27.223, d15, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5329402A/embodiment-4")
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
