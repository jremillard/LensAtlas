"""US7307797B2/embodiment-9: zoom lens, 11 elements, 5.28 to 50.72 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d14, d20, d22, d26; F/4 is assumed, no result depends on it
    1: (5.28, 4.0, 0.7, 16.594, 5.2331, 5.1335, 0.872302),
    2: (17.23, 4.0, 9.9286, 6.2602, 8.0229, 12.6767, 0.846773),
    3: (50.72, 4.0, 17.4428, 0.9, 18.9485, 7.1127, 0.906811),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 3.5604e-04, 4.9503e-07, 1.6624e-08, 4.0776e-09),
    18: (0.0, -4.6806e-04, -3.3313e-07, -1.5165e-06, 8.4085e-08),
    21: (0.14744, -6.3685e-05, 1.5223e-06, -1.3252e-07, 3.0861e-09),
}  # fmt: skip


def rows(d5, d14, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (35.456, 0.9, (1.84666, 23.78)),  # 1
        (21.617, 3.7, (1.48749, 70.45)),
        (INF, 0.15, None),
        (24.369, 2.7, (1.7725, 49.65)),
        (109.332, d5, None),  # 5
        (109.332, 0.63, (1.83481, 42.72)),
        (6.1, 3.5086, None),
        (INF, 4.4, (1.7725, 49.65)),
        (INF, 4.4, (1.7725, 49.65)),
        (INF, 0.3059, None),  # 10
        (-21.324, 0.72, (1.60602, 57.44)),
        (13.194, 0.3108, None),
        (22.481, 1.5, (1.84666, 23.78)),
        (-39.659, d14, None),  # 14: stop
        (INF, 0.9, None),  # 15
        (8.029, 1.94, (1.8061, 40.73)),
        (115.379, 1.8863, None),
        (10.921, 2.0, (1.66547, 55.18)),
        (-9.554, 0.58, (1.80518, 25.46)),
        (6.051, d20, None),  # 20
        (11.538, 1.6, (1.51835, 70.33)),
        (39.674, d22, None),
        (10.884, 2.0, (1.48749, 70.45)),
        (-34.597, 2.2424, None),
        (INF, 0.9, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7307797B2/embodiment-9")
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
