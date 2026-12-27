"""US9507169B2/example-9: zoom lens, 15 elements, 72.1 to 203.58 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d10, d18, d20
    1: (72.1, 4.12, 1.5, 22.338, 17.948, 12.22),
    2: (120.03, 4.12, 47.492, 16.29, 12.089, 18.078),
    3: (203.58, 4.12, 77.338, 1.5, 2.498, 27.669),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -8.2062e-06, -2.7516e-08, 1.5458e-10, 2.765e-13),
    18: (0.0, 4.5179e-06, -3.2091e-08, 1.7045e-10, 1.6525e-13),
    19: (0.0, -1.1842e-06, 3.2272e-08, 1.6678e-11, -2.0119e-12),
    20: (0.0, -3.6053e-06, 2.6782e-08, 1.7304e-10, -3.1306e-12),
}  # fmt: skip


def rows(d5, d10, d18, d20):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (173.721, 3.461, (1.7433, 49.22)),  # 1
        (-1601.2, 0.2, None),
        (131.511, 1.5, (1.6477, 33.84)),
        (55.998, 6.453, (1.497, 81.61)),
        (985.677, d5, None),  # 5
        (167.987, 1.0, (1.9108, 35.25)),
        (17.351, 4.043, (1.9212, 23.96)),
        (56.995, 1.875, None),
        (-67.89, 1.0, (1.9108, 35.25)),
        (2048.78, d10, None),  # 10
        (36.71, 3.312, (1.8061, 33.27)),
        (927.577, 3.317, None),
        (INF, 2.258, None),  # 13: stop
        (28.916, 4.607, (1.497, 81.61)),
        (-49.194, 1.0, (1.9037, 31.31)),  # 15
        (34.308, 2.09, None),
        (35.491, 4.271, (1.4971, 81.56)),
        (-39.801, d18, None),
        (6078.59, 1.0, (1.4971, 81.56)),
        (36.992, d20, None),  # 20
        (-148.25, 3.118, (1.5481, 45.82)),
        (-24.206, 5.641, None),
        (-19.741, 1.2, (1.9537, 32.32)),
        (-38.602, 3.73, None),
        (-17.269, 1.5, (1.4875, 70.44)),  # 25
        (170.496, 3.92, (1.8467, 23.78)),
        (-36.962, 12.5, None),
        (INF, 2.0, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9507169B2/example-9")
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
