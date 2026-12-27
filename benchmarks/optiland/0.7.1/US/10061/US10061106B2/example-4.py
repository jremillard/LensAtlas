"""US10061106B2/example-4: zoom lens, 17 elements, 12.24 to 97.97 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d13, d23, d26
    1: (12.24, 4.08, 0.6, 31.47, 15.0, 2.51, 4.49),
    2: (34.63, 4.08, 18.42, 14.62, 1.5, 10.33, 12.09),
    3: (97.97, 4.08, 45.75, 1.0, 1.5, 18.03, 12.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -8.3213e-06, 1.72264e-07, -6.40858e-10, 1.00485e-12),
    7: (0.0, -2.542e-05, 7.57557e-08, 9.39262e-10, -2.85886e-12),
    14: (0.0, -2.77268e-06, -2.34731e-08, 1.89595e-11, 0.0),
    15: (0.0, 1.36051e-05, -2.80361e-08, 1.6828e-11, 0.0),
    23: (0.0, 1.36523e-05, 4.37574e-09, -1.7356e-11, 0.0),
    27: (0.0, -1.0233e-06, 1.48818e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d23, d26):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (93.077, 2.25, (1.85478, 24.8)),  # 1
        (65.609, 6.23, (1.497, 81.54)),
        (16768.361, 0.15, None),
        (51.513, 4.53, (1.497, 81.54)),
        (165.049, d5, None),  # 5
        (334.432, 1.5, (1.88202, 37.22)),
        (15.107, 7.6, None),
        (-21.495, 1.0, (1.70154, 41.24)),
        (28.786, 5.28, (2.00069, 25.46)),
        (-31.185, 1.49, None),  # 10
        (-19.293, 1.0, (1.883, 40.76)),
        (-34.536, d12, None),
        (INF, d13, None),  # 13: stop
        (26.374, 3.56, (1.58313, 59.38)),
        (-350.236, 4.89, None),  # 15
        (36.741, 3.26, (1.51633, 64.14)),
        (-105.872, 0.2, None),
        (38.172, 1.0, (1.91082, 35.25)),
        (15.485, 2.59, (1.497, 81.54)),
        (25.277, 1.2, None),  # 20
        (21.663, 1.1, (1.74077, 27.79)),
        (15.717, 6.6, (1.497, 81.54)),
        (-42.684, d23, None),
        (-594.788, 0.9, (1.83481, 42.73)),
        (12.705, 2.5, (1.8081, 22.76)),  # 25
        (20.412, d26, None),
        (48.122, 8.77, (1.497, 81.54)),
        (-19.567, 1.0, (1.90366, 31.32)),
        (-25.046, 13.43, None),
        (INF, 4.0, (1.51633, 64.14)),  # 30
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10061106B2/example-4")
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
