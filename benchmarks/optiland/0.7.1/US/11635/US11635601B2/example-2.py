"""US11635601B2/example-2: zoom lens, 17 elements, 45.92 to 97.91 mm, f/4.1 to 4.11. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d3, d12, d28
    1: (45.92, 4.1, 1.76, 20.06, 4.0),
    2: (63.79, 4.1, 10.69, 12.92, 13.52),
    3: (97.91, 4.11, 25.07, 5.26, 24.81),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (0.0, 2.7867011e-06, 2.3413872e-11, -6.8235188e-12, 5.5756064e-15, 2.7429603e-17, 1.6840955e-20, 1.6520905e-22),
    7: (0.0, 1.8275543e-06, -1.6888327e-09, -3.446128e-12, -2.7487725e-15, 2.2812514e-17, 1.0757602e-19, 6.8722034e-23),
    14: (0.0, -4.9366946e-06, -6.135729e-10, 7.7733317e-12, 3.2644357e-15, -3.3561337e-18, 2.6472238e-19, -1.0563227e-22),
    15: (0.0, 2.7203192e-06, 3.7348831e-09, 2.4615102e-12, 1.4630513e-14, 3.2679801e-17, -1.5777862e-20, 3.1772245e-22),
    19: (0.0, 1.4389423e-06, 7.7268564e-09, -2.3899075e-11, 3.9616681e-14, 1.598847e-16, -1.2134454e-18, 1.6437571e-21),
}  # fmt: skip


def rows(d3, d12, d28):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (56.2333, 2.33, (1.91082, 35.25)),  # 1
        (38.777, 11.5, (1.62041, 60.29)),
        (551.567, d3, None),
        (190.5509, 1.4, (2.00069, 25.46)),
        (29.6859, 7.36, None),  # 5
        (-108.1152, 5.25, (1.58313, 59.38)),
        (-47.6815, 0.4, None),
        (-44.4368, 1.49, (1.48749, 70.24)),
        (31.569, 7.45, (1.84666, 23.78)),
        (-191.116, 9.72, None),  # 10
        (-45.3315, 1.05, (1.6516, 58.55)),
        (INF, d12, None),
        (INF, 3.92, None),  # 13: stop
        (36.5565, 5.89, (1.6935, 53.2)),
        (-82.2705, 3.48, None),  # 15
        (-183.3171, 1.21, (1.64769, 33.79)),
        (22.677, 8.17, (1.43875, 94.66)),
        (-54.3676, 2.05, None),
        (-93.494, 0.8, (1.62426, 23.43)),
        (-68.2903, 1.7, (1.48749, 70.24)),  # 20
        (52.562, 3.5, None),
        (33.7648, 9.09, (1.497, 81.54)),
        (-39.4538, 1.25, None),
        (-245.5976, 1.31, (1.67003, 47.23)),
        (86.073, 3.3, (1.5168, 64.2)),  # 25
        (-173.6561, 16.5, None),
        (-19.0122, 1.2, (1.90043, 37.37)),
        (-38.3286, d28, None),
        (-78.7358, 4.0, (2.00272, 19.32)),
        (-51.6974, 23.59, None),  # 30
        (INF, 3.2, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11635601B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
