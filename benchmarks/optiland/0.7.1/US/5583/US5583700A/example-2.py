"""Zoom lens, 21 elements, 9.5 to 133 mm, f/1.7 to 2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 19
EPD = 0.47  # no value depends on it

POSITIONS = {  # d8, d15, d18, d39
    1: (1.97, 47.43, 1.5, 8.254966),
    2: (16.12, 31.07, 3.71, 8.263367),
    3: (33.51, 10.57, 6.81, 8.258502),
    4: (46.77, 1.0, 3.13, 8.275028),
    5: (48.05, 1.85, 0.99, 8.286048),
}

ASPHERES = {  # surface: K, A8, A10
    13: (0.0, 9.659e-10, -6.497e-12),
}  # fmt: skip


def rows(d8, d15, d18, d39):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (1703.75, 2.5, 1.81265),  # 1
        (106.53, 6.44, None),
        (763.82, 8.23, 1.43496),
        (-122.79, 0.15, None),
        (92.73, 13.31, 1.49845),  # 5
        (-146.48, 0.15, None),
        (48.6, 7.2, 1.69979),
        (91.04, d8, None),
        (115.1, 1.0, 1.88814),
        (18.7, 3.64, None),  # 10
        (-56.81, 0.8, 1.80811),
        (98.0, 4.04, None),
        (-14.32, 0.8, 1.77621),
        (138.11, 4.74, 1.85501),
        (-23.37, d15, None),  # 15
        (-31.46, 0.9, 1.77621),
        (40.12, 4.27, 1.85501),
        (1585.12, d18, None),
        (INF, 1.81, None),
        (-518.14, 5.19, 1.72794),  # 20
        (-36.89, 0.1, None),
        (94.66, 7.82, 1.50014),
        (-30.42, 1.4, 1.88814),
        (-101.62, 0.1, None),
        (39.37, 10.42, 1.51356),  # 25
        (-33.16, 1.5, 1.80811),
        (277.25, 13.95, None),
        (1015.97, 7.37, 1.48915),
        (-41.9, 0.15, None),
        (68.12, 1.5, 1.83932),  # 30
        (24.32, 8.68, 1.48915),
        (-1018.3, 0.15, None),
        (101.48, 6.81, 1.51314),
        (-39.46, 1.4, 1.83932),
        (-1105.61, 0.15, None),  # 35
        (56.41, 6.45, 1.48915),
        (-66.16, 3.4, None),
        (INF, 55.5, 1.51825),
        (INF, d39, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583700A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^2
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
