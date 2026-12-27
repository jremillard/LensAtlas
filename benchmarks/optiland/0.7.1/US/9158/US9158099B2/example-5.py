"""US9158099B2/example-5: zoom lens, 11 elements, 4.49 to 103.77 mm, f/2.89 to 7.02. Optiland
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

POSITIONS = {  # focal length, F-number, d6, d12, d18, d20, d22
    1: (4.49, 2.89, 0.31, 18.5, 2.11, 2.61, 7.69),
    2: (21.05, 5.0, 10.56, 6.71, 12.44, 5.76, 3.96),
    3: (103.77, 7.02, 20.81, 0.54, 15.55, 10.55, 0.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 7.14419e-04, -9.92786e-06, -9.58646e-08, 0.0),
    10: (0.0, 6.15831e-04, -1.93202e-05, 0.0, 0.0),
    14: (0.0, -3.75974e-04, 8.77096e-07, -5.3336e-07, -1.13725e-08),
    15: (0.0, 3.00622e-04, 5.43055e-07, -5.32866e-07, 0.0),
    21: (0.0, -5.97082e-04, 0.0, 0.0, 0.0),
    22: (0.0, -2.46536e-04, 3.88957e-06, -9.51803e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (26.783, 0.9, (1.63493, 23.9)),  # 1
        (16.925, 0.9, None),
        (28.0, 1.8, (1.5311, 55.91)),
        (84.566, 0.15, None),
        (15.407, 2.5, (1.497, 81.54)),  # 5
        (338.274, d6, None),
        (12168.97, 0.3, (1.83481, 42.71)),
        (5.368, 2.6, None),
        (-11.502, 0.4, (1.74156, 49.21)),
        (20.854, 0.1, None),  # 10
        (12.658, 1.25, (1.94595, 17.98)),
        (-178.364, d12, None),
        (INF, 0.66, None),  # 13: stop
        (6.126, 1.87, (1.58313, 59.38)),
        (-25.571, 1.3, None),  # 15
        (37.078, 0.4, (1.91082, 35.25)),
        (4.697, 2.31, (1.48749, 70.23)),
        (-12.414, d18, None),
        (-18.971, 0.5, (1.5311, 55.91)),
        (17.585, d20, None),  # 20
        (157.227, 1.9, (1.5311, 55.91)),
        (-9.0, d22, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9158099B2/example-5")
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
