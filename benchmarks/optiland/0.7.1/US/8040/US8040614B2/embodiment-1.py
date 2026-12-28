"""US8040614B2/embodiment-1: zoom lens, 15 elements, 1 to 8.744 mm, f/1.85 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d10, d15, d21, d23, d29
    1: (1, 1.85, 0.158, 4.273, 1.418, 0.28, 0.6843),
    2: (2.958, 2.797, 2.397, 2.034, 0.596, 1.101, 0.6868),
    3: (8.744, 3.499, 4.117, 0.315, 1.352, 0.345, 0.6853),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, 0.001015, 1.049e-05, -8.895e-07, 2.578e-07),
    11: (0.0, -0.005189, -0.008656, 0.003275, 0.0),
    12: (0.0, -0.001253, -0.01662, 0.003966, -0.005395),
    15: (0.0, -0.008694, 0.003776, -0.006014, 0.00515),
    17: (0.0, -0.01007, 0.0002514, 0.0005201, -0.001011),
    18: (0.0, 0.00424, 0.002807, -0.001933, -0.0001387),
    22: (0.0, -0.01667, 0.002158, -0.00179, 0.001003),
    23: (0.0, -0.003251, -0.001023, -0.002629, 0.002566),
    24: (0.0, -0.0204, 0.02849, -0.02646, 0.01096),
    25: (0.0, -0.02822, 0.03626, -0.02788, 0.00898),
    27: (0.0, 0.03597, -0.009204, 0.002958, 0.0),
}


def rows(d10, d15, d21, d23, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (181.068, 0.226, (1.911, 35.3)),  # 1
        (8.4, 0.023, (1.534, 41.7)),
        (9.422, 0.63, None),
        (-18.13, 0.342, (1.652, 58.4)),
        (-13.618, 0.034, None),  # 5
        (-66.829, 0.213, (1.946, 18)),
        (11.207, 0.703, (1.835, 42.7)),
        (-11.782, 0.034, None),
        (5.85, 0.711, (1.883, 40.8)),
        (-34.273, d10, None),  # 10
        (-22.634, 0.158, (1.851, 40.1)),
        (1.781, 0.472, None),
        (-2.87, 0.113, (1.729, 54.7)),
        (3.337, 0.332, (2.002, 19.3)),
        (-22.634, d15, None),  # 15
        (INF, 0.358, None),  # 16: stop
        (2.57, 0.592, (1.851, 40.1)),
        (-5.253, 0.23, None),
        (23.989, 0.342, (1.487, 70.5)),
        (-4.749, 0.113, (2.001, 25.5)),  # 20
        (2.925, d21, None),
        (3.233, 0.512, (1.553, 71.7)),
        (-3.908, d23, None),
        (-22.634, 0.158, (1.689, 31.2)),
        (3.166, 0.63, None),  # 25
        (3.48, 0.573, (1.553, 71.7)),
        (-2.981, 0.837, None),
        (INF, 0.383, (1.517, 64.2)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8040614B2/embodiment-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
