"""US7319563B2/example-3: zoom lens, 6 elements, 5.96 to 17.34 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4

POSITIONS = {  # focal length, F-number, d4, d9, d11, d13; F/4 is assumed, no result depends on it
    1: (5.96, 4.0, 16.562, 3.23, 3.921, 0.633799),
    2: (10.05, 4.0, 6.242, 6.729, 4.102, 0.632447),
    3: (17.34, 4.0, 1.422, 15.4, 2.011, 0.610437),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.00818, 2.47026e-04, 4.7018e-06, -1.25469e-07, 1.58935e-09, 0.0, 0.0),
    6: (-0.898118, 6.71516e-04, 4.5241e-05, -9.63004e-06, 5.83782e-07, 0.0, 0.0),
    9: (0.0, 3.06701e-03, 3.60221e-04, -2.91776e-05, 2.00545e-06, 0.0, 0.0),
    10: (0.0, -3.51348e-04, 2.95595e-05, -6.84761e-06, 6.66102e-07, -3.56669e-08, 7.75914e-10),
    11: (0.0, -1.06774e-04, -1.66481e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (53.5, 1.5, (1.80431, 40.9)),  # 1
        (5.807, 1.5, None),
        (9.487, 1.8, (1.84666, 23.8)),
        (27.52, d4, None),  # 4: stop
        (INF, 0.9, None),  # 5
        (5.031, 2.35, (1.80431, 40.9)),
        (-5.088, 0.5, (1.69895, 30)),
        (3.876, 0.9, (1.60602, 57.4)),
        (5.41, d9, None),
        (24.154, 1.6, (1.66547, 55.2)),  # 10
        (-29.807, d11, None),
        (INF, 2.04, (1.5168, 64.2)),
        (INF, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7319563B2/example-3")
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
