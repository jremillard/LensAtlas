"""US9285570B2/example-7: zoom lens, 10 elements, 4.59 to 17.7 mm, f/1.85 to 2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d19
    1: (4.59, 1.85, 0.3, 15.39, 2.6, 4.24),
    2: (8.8, 2.21, 4.41, 6.21, 3.77, 6.11),
    3: (17.7, 2.75, 11.27, 1.01, 5.89, 8.14),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -2.984e-04, -4.77058e-06, 0.0),
    12: (0.0, 5.68408e-04, -1.01359e-05, 2.33434e-07),
    17: (0.0, -3.00895e-04, 6.51196e-06, 0.0),
    18: (0.0, -1.48167e-04, 2.74589e-06, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (30.801, 0.65, (1.94595, 17.98)),  # 1
        (19.462, 2.33, (1.91082, 35.25)),
        (221.469, d3, None),
        (66.846, 0.4, (1.91082, 35.25)),
        (6.458, 3.43, None),  # 5
        (-24.711, 0.4, (1.91082, 35.25)),
        (25.114, 0.28, None),
        (15.744, 1.74, (1.94595, 17.98)),
        (-82.384, d9, None),
        (INF, 0.1, None),  # 10: stop
        (6.485, 2.11, (1.7432, 49.29)),
        (-27.523, 0.4, None),
        (12.878, 1.17, (1.83481, 42.71)),
        (-76.395, 0.4, (1.84666, 23.78)),
        (4.92, 1.32, None),  # 15
        (-14.943, 0.97, (1.497, 81.54)),
        (-7.709, d17, None),
        (10.579, 1.18, (1.52542, 55.78)),
        (31.493, d19, None),
        (INF, 0.3, (1.51633, 64.14)),  # 20
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9285570B2/example-7")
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
