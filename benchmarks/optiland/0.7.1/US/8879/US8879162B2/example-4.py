"""US8879162B2/example-4: zoom lens, 6 elements, 5.18 to 19.88 mm, f/2.96 to 6.7. Optiland 0.7.1.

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
    1: (5.18, 2.96, 10.62, 2.37, 3.97),
    2: (9.88, 4.19, 4.27, 7.99, 3.47),
    3: (19.88, 6.7, 0.5, 18.38, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.39425e-03, -6.0942e-05, 1.34243e-06, -1.29957e-08),
    2: (-0.374, 7.11209e-04, 3.55068e-05, -2.54955e-06, 0.0),
    3: (0.0, -1.1219e-03, 0.0, 0.0, 0.0),
    4: (0.0, -9.95014e-04, -2.7605e-05, 1.4764e-06, -2.0923e-08),
    6: (0.37, -2.393e-03, 5.30081e-06, -2.82042e-05, 0.0),
    7: (0.0, 3.79008e-04, 5.93252e-05, -2.51578e-05, 0.0),
    12: (0.0, 6.34942e-04, -1.39741e-05, 4.07374e-07, -4.92068e-09),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-17.515, 0.7, (1.53071, 55.69)),  # 1
        (4.849, 1.0, None),
        (6.696, 1.8, (1.63493, 23.9)),
        (14.0, d4, None),
        (INF, 0.74, None),  # 5: stop
        (4.371, 1.38, (1.58313, 59.46)),
        (-11.511, 0.1, None),
        (7.711, 1.25, (1.58313, 59.38)),
        (-11.568, 0.4, (1.64769, 33.79)),
        (3.15, d10, None),  # 10
        (-63.056, 1.63, (1.53071, 55.69)),
        (-8.183, d12, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8879162B2/example-4")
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
