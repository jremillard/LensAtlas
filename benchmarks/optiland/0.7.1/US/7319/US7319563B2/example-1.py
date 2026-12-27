"""US7319563B2/example-1: zoom lens, 6 elements, 5.96 to 17.33 mm. Optiland 0.7.1.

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
    1: (5.96, 4.0, 16.617, 3.623, 3.693, 0.621675),
    2: (10.05, 4.0, 6.29, 7.346, 3.809, 0.615597),
    3: (17.33, 4.0, 1.446, 15.861, 2.014, 0.584442),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.977657, 2.28982e-04, 5.23582e-06, -1.4091e-07, 1.75832e-09, 0.0, 0.0),
    6: (-0.800021, 6.95507e-04, 5.28765e-05, -8.58817e-06, 5.02626e-07, 0.0, 0.0),
    9: (0.0, 3.02252e-03, 4.4849e-04, -6.9534e-05, 9.47521e-06, 0.0, 0.0),
    10: (0.0, -2.64986e-04, 3.68409e-05, -6.13395e-06, 4.94345e-07, -2.2063e-08, 4.04724e-10),
    11: (0.0, -3.99524e-05, -1.19838e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (49.16, 1.5, (1.80431, 40.9)),  # 1
        (5.848, 1.5, None),
        (9.403, 1.8, (1.84666, 23.8)),
        (26.468, d4, None),  # 4: stop
        (INF, 0.9, None),  # 5
        (4.968, 2.35, (1.80431, 40.9)),
        (-5.46, 0.5, (1.71736, 29.5)),
        (4.002, 0.9, (1.66547, 55.2)),
        (5.329, d9, None),
        (16.627, 1.35, (1.66547, 55.2)),  # 10
        (-41.093, d11, None),
        (INF, 2.04, (1.5168, 64.2)),
        (INF, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7319563B2/example-1")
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
