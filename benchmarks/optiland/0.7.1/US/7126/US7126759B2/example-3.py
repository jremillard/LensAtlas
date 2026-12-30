"""Zoom lens, 16 elements, 17.55 to 53.4 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.88  # no value depends on it

POSITIONS = {  # d7, d15, d21, d28
    1: (39.3359, 1.35, 17.0734, 38.44768),
    2: (16.2369, 10.8592, 12.5106, 41.41228),
    3: (1.75, 22.2313, 5.5261, 54.91327),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, -3.1938e-06, -4.9432e-09, 7.5106e-13, -1.3241e-14, -4.4693e-18),
    14: (0.0, 1e-08, 3.7525e-10, 1.0892e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (41.749, 2.0, 1.79952),  # 1
        (22.5226, 14.4873, None),
        (74.2071, 2.0, 1.796681),
        (38.7933, 8.0658, None),
        (-92.4063, 1.3, 1.56907),  # 5
        (58.4359, 3.736, 1.84666),
        (289.3259, d7, None),
        (180.6275, 4.2583, 1.6968),
        (-50.6496, 1.0, 1.84666),
        (-80.4575, 0.1, None),  # 10
        (41.9083, 1.0, 1.84666),
        (25.4611, 6.0, 1.48749),
        (157.3587, 4.484, None),
        (43.2622, 5.7575, 1.713),
        (-259.6633, d15, None),  # 15
        (INF, 1.2, None),
        (128.9726, 4.3615, 1.84666),
        (-24.3308, 1.0, 1.804),
        (49.4407, 2.5995, None),
        (-31.3713, 1.0, 1.804),  # 20
        (115.9859, d21, None),
        (368.8076, 5.0, 1.49782),
        (-28.1873, 0.1, None),
        (159.2657, 2.7, 1.618),
        (-123.3241, 0.1, None),  # 25
        (65.0663, 5.7301, 1.49782),
        (-28.1289, 1.0, 1.84666),
        (-106.6177, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7126759B2/example-3")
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
