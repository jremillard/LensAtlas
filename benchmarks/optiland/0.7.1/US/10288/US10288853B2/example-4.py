"""Zoom lens, 14 elements, 5.36 to 15.33 mm, f/1.88 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d10, d11, d19, d21
    1: (1.44, 9.943, 8.598, 2.901, 1.48),
    2: (7.342, 4.041, 5.838, 2.754, 4.383),
    3: (8.653, 2.73, 0.5, 2.913, 9.563),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.00015236, 1.0346e-05, -2.2107e-07, 2.3641e-09, -9.8379e-12),
    6: (-2.1864, 0.00041224, 2.4314e-07, 6.3054e-07, -2.2307e-08, 2.6591e-10),
    12: (0.05217, -2.7592e-06, 1.2876e-05, 4.168e-07, -2.5439e-08, 2.4263e-10),
    13: (0.0, 0.00032293, 4.7513e-05, -7.8634e-07, -1.1284e-08, 1.6793e-10),
    14: (-2.1361, 9.2149e-05, 4.2345e-05, -2.0336e-06, 3.9889e-08, -3.022e-10),
    24: (0.0, 0.00027018, -9.7607e-06, -6.0445e-08, 1.2107e-08, -2.7572e-10),
    25: (0.0, 0.00043505, -3.4311e-05, 5.9244e-07, -2.4476e-09, -6.4554e-11),
}  # fmt: skip


def rows(d4, d10, d11, d19, d21):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (18.837, 1.26, 1.80518),  # 1
        (14.674, 0.01, 1.5141),
        (14.674, 4.19, 1.734),
        (34.23, d4, None),
        (872.881, 1.286, 1.80139),  # 5
        (6.57, 5.316, None),
        (-7.434, 0.65, 1.83481),
        (-11.422, 0.15, None),
        (3710.155, 1.569, 1.94595),
        (-30.926, d10, None),  # 10
        (INF, d11, None),
        (13.561, 1.666, 1.80139),
        (3803.986, 0.2, None),
        (15.49, 0.879, 1.75501),
        (8.721, 0.01, 1.5141),  # 15
        (8.721, 3.887, 1.497),
        (-11.244, 0.15, None),
        (59.415, 1.115, 1.78472),
        (8.418, d19, None),
        (36.903, 1.597, 1.497),  # 20
        (-16.843, d21, None),
        (26.652, 2.234, 1.497),
        (-32.621, 1.425, None),
        (-17.057, 2.267, 1.53048),
        (-103.31, 0.5, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, 1.329, None),
        (INF, 0.5, 1.5168),
        (INF, 1.0, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10288853B2/example-4")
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
