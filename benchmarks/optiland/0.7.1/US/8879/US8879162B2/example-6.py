"""US8879162B2/example-6: zoom lens, 6 elements, 4.99 to 19.16 mm, f/2.95 to 6.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.99, 2.95, 10.63, 2.37, 3.91),
    2: (9.52, 4.19, 4.33, 8.09, 3.35),
    3: (19.16, 6.68, 0.51, 18.46, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.30625e-03, -6.92556e-05, 1.71259e-06, -1.77917e-08),
    2: (-0.572, 1.11928e-03, 3.06525e-05, -2.036e-06, 0.0),
    3: (0.0, -8.4969e-04, 0.0, 0.0, 0.0),
    4: (0.0, -9.95014e-04, -2.7605e-05, 1.4764e-06, -2.0923e-08),
    6: (0.37, -2.29302e-03, -1.20091e-05, -2.23007e-05, 0.0),
    7: (0.0, 4.162e-04, 4.10538e-05, -1.97552e-05, 0.0),
    12: (0.0, 6.34942e-04, -1.39741e-05, 4.07374e-07, -4.92068e-09),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-26.034, 0.1, (1.53071, 55.69)),  # 1
        (4.86, 1.5, None),
        (7.865, 1.6, (1.63493, 23.9)),
        (14.0, d4, None),
        (INF, 0.74, None),  # 5: stop
        (4.429, 1.48, (1.58313, 59.46)),
        (-11.55, 0.1, None),
        (7.628, 1.2, (1.58313, 59.38)),
        (-17.498, 0.4, (1.64769, 33.79)),
        (3.174, d10, None),  # 10
        (-94.557, 1.79, (1.53071, 55.69)),
        (-8.432, d12, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8879162B2/example-6")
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
