"""Zoom lens, 22 elements, 8.75 to 127 mm, f/1.72 to 2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d8, d18, d21
    1: (0.6738, 38.5731, 7.9358),
    2: (30.2143, 4.9655, 12.0029),
    3: (39.6408, 3.1477, 4.3941),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -3.9671e-05, -1.7847e-08, -7.8052e-10),
}  # fmt: skip


def rows(d8, d18, d21):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (275.43, 1.7, 1.80518),  # 1
        (76.558, 3.98, None),
        (107.226, 10.15, 1.43875),
        (-218.065, 7.73, None),
        (70.934, 9.65, 1.59319),  # 5
        (-1255.712, 0.1, None),
        (48.838, 7.35, 1.59319),
        (149.387, d8, None),
        (194.056, 0.9, 1.90265),
        (12.514, 5.2, None),  # 10
        (-26.114, 2.5, 1.86074),
        (-14.932, 0.9, 1.7481),
        (43.5, 0.16, 1.49521),
        (36.157, 0.1, None),
        (30.717, 5.6, 1.6175),  # 15
        (-18.277, 1.1, None),
        (-14.706, 1.0, 1.84042),
        (-25.603, d18, None),
        (-25.963, 0.9, 1.80411),
        (45.823, 2.45, 1.86074),  # 20
        (-222.186, d21, None),
        (-65.33, 2.65, 1.4645),
        (-31.045, 0.1, None),
        (63.336, 3.85, 1.4645),
        (-120.217, 0.1, None),  # 25
        (56.003, 7.55, 1.4645),
        (-35.53, 1.7, 1.84042),
        (-82.313, 35.63, None),
        (36.469, 6.4, 1.4645),
        (-55.715, 0.7, None),  # 30
        (-78.614, 1.5, 1.86994),
        (27.358, 7.2, 1.4645),
        (-51.893, 0.1, None),
        (208.934, 5.3, 1.51454),
        (-27.295, 1.5, 1.86994),  # 35
        (-83.523, 0.1, None),
        (29.518, 4.6, 1.4645),
        (-907.535, 10.0, None),
        (INF, 30.0, 1.60342),
        (INF, 16.2, 1.5168),  # 40
        (INF, 1.33, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5579172A/embodiment-8")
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
