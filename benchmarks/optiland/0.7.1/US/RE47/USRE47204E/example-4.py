"""USRE47204E/example-4: zoom lens, 7 elements, 4.7 to 27.01 mm, f/3.4 to 6.52. Optiland 0.7.1.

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
    1: (4.7, 3.4, 18.47, 3.84, 3.31),
    2: (10.51, 4.93, 6.37, 9.46, 3.77),
    3: (27.01, 6.52, 0.81, 27.33, 3.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.10813e-04, 1.52043e-06, 0.0, 0.0),
    4: (0.0, -3.7565e-04, 1.62042e-06, -1.43158e-08, -2.87193e-09),
    6: (0.0, -6.66112e-04, -2.17841e-05, 9.34287e-07, -7.54418e-08),
    7: (0.0, 3.58972e-04, -8.61359e-06, 0.0, 0.0),
    12: (0.0, 1.07879e-04, 2.97445e-06, 0.0, 0.0),
    13: (0.0, -2.10229e-03, 4.77762e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-107.388, 0.4, (1.72916, 54.68)),  # 1
        (6.785, 1.78, None),
        (11.904, 1.69, (1.63493, 23.9)),
        (27.575, d4, None),
        (INF, -0.2, None),  # 5: stop
        (5.467, 1.71, (1.58313, 59.38)),
        (-20.023, 0.12, None),
        (7.621, 1.35, (1.7725, 49.6)),
        (INF, 0.4, (1.68893, 31.07)),
        (3.618, d10, None),  # 10
        (-55.556, 1.6, (1.53071, 55.69)),
        (-9.756, d12, None),
        (-56.0, 0.4, (1.53071, 55.69)),
        (-57.65, 0.3, None),
        (INF, 0.3, (1.51633, 64.14)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("USRE47204E/example-4")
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
